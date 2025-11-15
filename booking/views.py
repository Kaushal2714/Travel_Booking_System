from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Package, Booking

def home(request):
    packages = Package.objects.all()
    return render(request, 'home.html', {'packages': packages})

def package_detail(request, pk):
    package = get_object_or_404(Package, pk=pk)
    return render(request, 'package_detail.html', {'package': package})

@login_required
def book_package(request, pk):
    package = get_object_or_404(Package, pk=pk)
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        date = request.POST['date']
        persons = int(request.POST['persons'])
        total = package.price * persons
        
        Booking.objects.create(
            user=request.user,
            package=package,
            name=name,
            email=email,
            phone=phone,
            date=date,
            persons=persons,
            total_price=total
        )
        messages.success(request, 'Booking successful!')
        return redirect('my_bookings')
    return render(request, 'book.html', {'package': package})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'my_bookings.html', {'bookings': bookings})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome to TravelBook!')
            return redirect('home')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('home')
