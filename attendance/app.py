class AttendanceConfig(AppConfig):
    name = 'attendance'
    verbose_name = '2. Attendance'
from django.apps import AppConfig

class AttendanceConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'attendance'
    verbose_name = 'Attendance'

    def ready(self):
        from django.urls import path
        from django.contrib import admin
        from .admin_views import monthly_attendance_report

        admin.site.get_urls = lambda: [
            path('attendance-monthly-report/', admin.site.admin_view(monthly_attendance_report))
        ] + admin.site.get_urls()
from django.apps import AppConfig

class AttendanceConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'attendance'
    verbose_name = 'Attendance'

    def ready(self):
        from django.urls import path
        from django.contrib import admin
        from .admin_views import monthly_attendance_report

        admin.site.get_urls = lambda: [
            path('attendance-monthly-report/', admin.site.admin_view(monthly_attendance_report))
        ] + admin.site.get_urls()
