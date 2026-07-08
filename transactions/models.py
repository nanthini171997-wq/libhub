from django.db import models
from members.models import Member
from bookcatalog.models import Book


class Transaction(models.Model):

    STATUS = [
        ('ISSUED', 'Issued'),
        ('RETURNED', 'Returned'),
    ]

    member = models.ForeignKey(
        Member,
        on_delete=models.CASCADE
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.CASCADE
    )

    issue_date = models.DateField()

    due_date = models.DateField()

    return_date = models.DateField(
        null=True,
        blank=True
    )

    fine_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='ISSUED'
    )

    def __str__(self):
        return f"{self.member.name} - {self.book.title}"