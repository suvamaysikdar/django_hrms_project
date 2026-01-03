from django.contrib import admin
from django.contrib.auth.models import User, Group

admin.site.unregister(User)
admin.site.unregister(Group)

from django.contrib import admin
from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "employee_id",
        "name",
        "department",
        "designation",
        "mobile_number",
    )

    search_fields = ("name", "employee_id", "mobile_number")
    list_filter = ("department", "designation")

    fieldsets = (
        ("Basic Information", {
            "fields": ("employee_id", "name", "date_of_birth", "father_name")
        }),
        ("Work Details", {
            "fields": ("department", "designation", "per_day_salary")
        }),
        ("Contact Details", {
            "fields": ("mobile_number", "address")
        }),
    )
