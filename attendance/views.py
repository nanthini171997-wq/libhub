from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Attendance
from .serializers import AttendanceSerializer


class AttendanceListView(APIView):

    def get(self, request):
        attendance = Attendance.objects.all()
        serializer = AttendanceSerializer(attendance, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AttendanceSerializer(data=request.data)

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


class AttendanceDetailView(APIView):

    def get_object(self, pk):
        try:
            return Attendance.objects.get(pk=pk)
        except Attendance.DoesNotExist:
            return None

    def get(self, request, pk):
        attendance = self.get_object(pk)

        if attendance is None:
            return Response(
                {"message": "Attendance Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = AttendanceSerializer(attendance)
        return Response(serializer.data)

    def put(self, request, pk):
        attendance = self.get_object(pk)

        if attendance is None:
            return Response(
                {"message": "Attendance Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = AttendanceSerializer(
            attendance,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    def delete(self, request, pk):
        attendance = self.get_object(pk)

        if attendance is None:
            return Response(
                {"message": "Attendance Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        attendance.delete()

        return Response(
            {"message": "Attendance Deleted Successfully"}
        )