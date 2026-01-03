from django.shortcuts import render, redirect
from .forms import AttendanceForm

def add_attendance(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('add_attendance')
    else:
        form = AttendanceForm()

    return render(request, 'attendance/add_attendance.html', {'form': form})
from django.shortcuts import render
from django.db.models import Count
from .models import Attendance
from employees.models import Employee

def monthly_report(request):
    employees = Employee.objects.all()
    report = None

    if request.method == 'POST':
        employee_id = request.POST.get('employee')
        month = request.POST.get('month')  # format: YYYY-MM

        year, month = month.split('-')

        report = Attendance.objects.filter(
            employee_id=employee_id,
            date__year=year,
            date__month=month
        ).values('status').annotate(total=Count('status'))

    return render(request, 'attendance/monthly_report.html', {
        'employees': employees,
        'report': report
    })
