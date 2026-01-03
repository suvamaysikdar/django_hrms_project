from django.db import models

class Employee(models.Model):
    employee_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)

    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)

    per_day_salary = models.DecimalField(max_digits=10, decimal_places=2)

    # 🔽 NEW FIELDS
    date_of_birth = models.DateField(null=True, blank=True)
    father_name = models.CharField(max_length=100, null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    mobile_number = models.CharField(max_length=15, null=True, blank=True)

    def __str__(self):
        return f"{self.employee_id} - {self.name}"
