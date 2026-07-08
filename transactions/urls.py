from django.urls import path

from .views import (
    TransactionListView,
    TransactionDetailView,
    ReturnBookView,
)

urlpatterns = [

    path(
        '',
        TransactionListView.as_view()
    ),

    path(
        '<int:pk>/',
        TransactionDetailView.as_view()
    ),

    path(
        '<int:pk>/return/',
        ReturnBookView.as_view()
    ),
]