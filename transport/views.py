from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import BusForm
from datetime import date
from .models import Bus, Student, Attendance,Route
from .forms import RouteForm


@login_required
def bus_list(request):
    buses = Bus.objects.all()
    return render(request, 'transport/bus_list.html', {'buses': buses})


@login_required
def add_bus(request):
    form = BusForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('bus_list')
    return render(request, 'transport/add_bus.html', {'form': form})


@login_required
def delete_bus(request, id):
    bus = get_object_or_404(Bus, id=id)
    bus.delete()
    return redirect('bus_list')


@login_required
def mark_attendance(request):
    if request.user.profile.role != "DRIVER":
        return redirect('home')

    bus = Bus.objects.filter(driver__user=request.user).first()

    if not bus:
        return render(request, 'transport/mark_attendance.html', {
            'error': 'No bus assigned to you.'
        })

    students = Student.objects.filter(bus=bus)

    if request.method == "POST":
        student_id = request.POST.get('student_id')
        student = get_object_or_404(Student, id=student_id)

        Attendance.objects.update_or_create(
            student=student,
            date=date.today(),
            defaults={'entered_bus': True}
        )

        return redirect('mark_attendance')

    return render(request, 'transport/mark_attendance.html', {
        'students': students
    })


@login_required
def add_route(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    form = RouteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('admin_dashboard')

    return render(request, 'transport/add_route.html', {'form': form})
# Create your views here.
