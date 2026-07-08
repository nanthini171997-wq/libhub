from datetime import timedelta
from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Transaction
from .serializers import TransactionSerializer


class TransactionListView(APIView):

    def get(self, request):

        transactions = Transaction.objects.all()

        serializer = TransactionSerializer(
            transactions,
            many=True
        )

        return Response(serializer.data)

    def post(self, request):

        serializer = TransactionSerializer(
            data=request.data
        )

        if serializer.is_valid():

            book = serializer.validated_data["book"]

            if book.available_quantity <= 0:

                return Response(
                    {
                        "message": "Book Not Available"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            book.available_quantity -= 1
            book.save()

            transaction = serializer.save(
                issue_date=timezone.now().date(),
                due_date=timezone.now().date() + timedelta(days=20)
            )

            return Response(
                TransactionSerializer(transaction).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class TransactionDetailView(APIView):

    def get_object(self, pk):

        try:
            return Transaction.objects.get(pk=pk)

        except Transaction.DoesNotExist:
            return None

    def get(self, request, pk):

        transaction = self.get_object(pk)

        if transaction is None:

            return Response(
                {
                    "message": "Transaction Not Found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TransactionSerializer(transaction)

        return Response(serializer.data)

    def put(self, request, pk):

        transaction = self.get_object(pk)

        if transaction is None:

            return Response(
                {
                    "message": "Transaction Not Found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TransactionSerializer(
            transaction,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):

        transaction = self.get_object(pk)

        if transaction is None:

            return Response(
                {
                    "message": "Transaction Not Found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        book = transaction.book

        book.available_quantity += 1
        book.save()

        transaction.delete()

        return Response(
            {
                "message": "Transaction Deleted Successfully"
            }
        )


class ReturnBookView(APIView):

    def post(self, request, pk):

        try:
            transaction = Transaction.objects.get(pk=pk)

        except Transaction.DoesNotExist:

            return Response(
                {
                    "message": "Transaction Not Found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        if transaction.status == "RETURNED":

            return Response(
                {
                    "message": "Book Already Returned"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        transaction.status = "RETURNED"

        transaction.return_date = timezone.now().date()

        if transaction.return_date > transaction.due_date:

            late_days = (
                transaction.return_date
                - transaction.due_date
            ).days

            transaction.fine_amount = late_days * 5

        transaction.save()

        book = transaction.book

        book.available_quantity += 1

        book.save()

        return Response(
            {
                "message": "Book Returned Successfully",
                "fine_amount": transaction.fine_amount
            }
        )