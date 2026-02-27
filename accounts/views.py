from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import DriverCreationForm

@login_required
def add_driver(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    form = DriverCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('admin_dashboard')

    return render(request, 'accounts/add_driver.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # role-based redirect
            if user.profile.role == "ADMIN":
                return redirect('admin_dashboard')
            elif user.profile.role == "DRIVER":
                return redirect('driver_dashboard')
            else:
                return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('home')
