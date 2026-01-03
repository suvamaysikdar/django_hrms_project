from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from datetime import date
import calendar

from .models import Attendance
from employees.models import Employee
from .utils import calculate_monthly_salary


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("employee", "date", "status")
    list_filter = ("status", "date")  # right-side filter

    change_list_template = "admin/attendance/attendance_changelist.html"

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path(
                "salary-report/",
                self.admin_site.admin_view(self.salary_report),
                name="attendance_salary_report",
            ),
        ]
        return custom_urls + urls

    def salary_report(self, request):
        today = date.today()

        # GET params
        year = int(request.GET.get("year", today.year))
        month = int(request.GET.get("month", today.month))

        data = []
        for emp in Employee.objects.all():
            result = calculate_monthly_salary(emp, year, month)
            data.append({
                "employee_id": emp.employee_id,
                "name": emp.name,
                "present": result["present_days"],
                "salary": result["salary"],
            })

        context = {
            "data": data,
            "year": year,
            "month": month,
            "month_name": calendar.month_name[month],
            "months": [(i, calendar.month_name[i]) for i in range(1, 13)],
            "years": range(2020, today.year + 1),
            "title": "Monthly Salary Report",
        }

        return render(
            request,
            "admin/attendance/salary_report.html",
            context,
        )
