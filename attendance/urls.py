from django.urls import path
from .views import AttendanceListView, AttendanceDetailView

urlpatterns = [
    path('', AttendanceListView.as_view()),
    path('<int:pk>/', AttendanceDetailView.as_view()),
]