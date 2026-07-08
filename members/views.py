from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Member
from .serializers import MemberSerializer


class MemberListView(APIView):

    def get(self, request):
        members = Member.objects.all()
        serializer = MemberSerializer(members, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MemberSerializer(data=request.data)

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


class MemberDetailView(APIView):

    def get_object(self, pk):
        try:
            return Member.objects.get(pk=pk)
        except Member.DoesNotExist:
            return None

    def get(self, request, pk):
        member = self.get_object(pk)

        if member is None:
            return Response(
                {"message": "Member Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = MemberSerializer(member)
        return Response(serializer.data)

    def put(self, request, pk):
        member = self.get_object(pk)

        if member is None:
            return Response(
                {"message": "Member Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = MemberSerializer(
            member,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):
        member = self.get_object(pk)

        if member is None:
            return Response(
                {"message": "Member Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        member.delete()

        return Response(
            {"message": "Member Deleted Successfully"}
        )