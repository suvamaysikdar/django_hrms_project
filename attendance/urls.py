from django.urls import path
from .views import add_attendance

urlpatterns = [
    path('add/', add_attendance, name='add_attendance'),
]
from .views import monthly_report

urlpatterns = [
    path('add/', add_attendance, name='add_attendance'),
    path('monthly-report/', monthly_report, name='monthly_report'),
]
