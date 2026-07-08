from django.db import models
from datetime import timedelta
from django.utils import timezone


class Member(models.Model):

    STATUS = [
        ('ACTIVE', 'Active'),
        ('CANCELLED', 'Cancelled'),
    ]

    membership_id = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(
        max_length=100
    )

    phone = models.CharField(
        max_length=15
    )

    email = models.EmailField()

    address = models.TextField()

    join_date = models.DateField(
        auto_now_add=True
    )

    expiry_date = models.DateField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='ACTIVE'
    )

    @property
    def is_expired(self):

        return (
            self.expiry_date
            < timezone.now().date()
        )

    def save(self, *args, **kwargs):

        if not self.expiry_date:

            self.expiry_date = (
                timezone.now().date()
                + timedelta(days=60)
            )

        if (
            self.expiry_date
            < timezone.now().date()
        ):

            self.status = 'CANCELLED'

        super().save(*args, **kwargs)

    def __str__(self):

        return self.name