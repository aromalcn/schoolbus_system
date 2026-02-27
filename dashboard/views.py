from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from transport.models import Driver, Route

@login_required
def admin_dashboard(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    return render(request, 'dashboard/admin_dashboard.html')

@login_required
def driver_dashboard(request):
    if request.user.profile.role != "DRIVER":
        return redirect('home')

    driver = Driver.objects.get(user=request.user)
    route = Route.objects.filter(driver=driver).first()

    return render(request, 'dashboard/driver_dashboard.html', {
        'route': route
    })
from transport.models import Attendance, Student

@login_required
def parent_dashboard(request):
    if request.user.profile.role != "PARENT":
        return redirect('home')

    student = Student.objects.filter(parent__user=request.user).first()
    attendance = Attendance.objects.filter(student=student).order_by('-date')

    return render(request, 'dashboard/parent_dashboard.html', {
        'student': student,
        'attendance': attendance
    })

