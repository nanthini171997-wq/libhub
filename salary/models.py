from django.db import models
from employees.models import Employee


class Salary(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='salary_records'
    )

    month = models.CharField(
        max_length=20
    )

    year = models.PositiveIntegerField()

    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    present_days = models.PositiveIntegerField(
        default=0
    )

    leave_days = models.PositiveIntegerField(
        default=0
    )

    net_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    class Meta:

        unique_together = (
            'employee',
            'month',
            'year'
        )

    def __str__(self):

        return (
            f"{self.employee.name} - "
            f"{self.month} {self.year}"
        )