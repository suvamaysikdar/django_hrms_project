from django.db.models import Count
from datetime import date
from .models import Attendance

def calculate_monthly_salary(employee, year, month):
    present_days = Attendance.objects.filter(
        employee=employee,
        date__year=year,
        date__month=month,
        status="Present"
    ).count()

    salary = present_days * employee.per_day_salary

    return {
        "present_days": present_days,
        "salary": salary
    }
