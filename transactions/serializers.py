from rest_framework import serializers
from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Transaction
        fields = "__all__"
        read_only_fields = (
            "issue_date",
            "due_date",
            "return_date",
            "fine_amount",
            "status",
        )