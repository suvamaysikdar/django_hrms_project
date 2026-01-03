from django.shortcuts import render
from django.db.models import Count
from django.db.models.functions import TruncMonth
from .models import Attendance

def monthly_attendance_report(request):
    data = (
        Attendance.objects
        .annotate(month=TruncMonth('date'))
        .values('employee__employee_id', 'employee__name', 'month', 'status')
        .annotate(total=Count('id'))
        .order_by('month')
    )

    report = {}

    for row in data:
        key = (row['employee__employee_id'], row['employee__name'], row['month'])
        if key not in report:
            report[key] = {'present': 0, 'absent': 0, 'leave': 0}
        report[key][row['status']] = row['total']

    context = {
        'report': report
    }

    return render(request, 'attendance/monthly_report.html', context)
