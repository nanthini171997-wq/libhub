from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):

    class Meta:
        model = Book
        fields = '__all__'

    def validate(self, data):

        quantity = data.get('quantity')

        if quantity <= 0:

            raise serializers.ValidationError(
                "Quantity must be greater than 0"
            )

        return data