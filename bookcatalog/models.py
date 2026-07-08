from django.db import models


class Book(models.Model):

    BOOK_TYPES = [
        ('BOOK', 'Book'),
        ('JOURNAL', 'Journal'),
        ('MAGAZINE', 'Magazine'),
        ('NEWSPAPER', 'Newspaper'),
    ]

    shelf_no = models.CharField(
        max_length=20
    )

    title = models.CharField(
        max_length=200
    )

    author = models.CharField(
        max_length=100
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    available_quantity = models.PositiveIntegerField(
        default=1
    )

    book_type = models.CharField(
        max_length=20,
        choices=BOOK_TYPES,
        default='BOOK'
    )

    def save(self, *args, **kwargs):

        if not self.pk:
            self.available_quantity = self.quantity

        super().save(*args, **kwargs)

    def __str__(self):

        return self.title