from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Salary
from .serializers import SalarySerializer


class SalaryListView(APIView):

    def get(self, request):
        salary = Salary.objects.all()
        serializer = SalarySerializer(salary, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SalarySerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class SalaryDetailView(APIView):

    def get_object(self, pk):
        try:
            return Salary.objects.get(pk=pk)
        except Salary.DoesNotExist:
            return None

    def get(self, request, pk):

        salary = self.get_object(pk)

        if salary is None:
            return Response(
                {"message": "Salary Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = SalarySerializer(salary)
        return Response(serializer.data)

    def put(self, request, pk):

        salary = self.get_object(pk)

        if salary is None:
            return Response(
                {"message": "Salary Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = SalarySerializer(
            salary,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):

        salary = self.get_object(pk)

        if salary is None:
            return Response(
                {"message": "Salary Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        salary.delete()

        return Response(
            {"message": "Salary Deleted Successfully"}
        )