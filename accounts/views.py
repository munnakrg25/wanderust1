from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages


# Create your views here.
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

# for authentication

from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate

def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        password2 = request.POST['password2']

        if password != password2:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('signup')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('signup')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()

        messages.success(request, "Account created successfully. Please login.")
        return redirect('login')

    return render(request, 'authentic/signup.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('profile') 
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'authentic/login.html')


def user_logout(request):
    logout(request)
    return redirect('home')

from django.contrib.auth.decorators import login_required
from .models import Destination, Booking, Profile, Service, ServiceBooking
from .forms import BookingForm, ProfileUpdateForm, UserUpdateForm


# def destinations(request):
#     destinations = Destination.objects.all()
#     return render(request, 'destinations.html', {
#         'destinations': destinations
#     })


@login_required(login_url='login')
def booking(request):
    city_id = request.GET.get('city')

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.save()
            return redirect('home')
    else:
        form = BookingForm(initial={'city': city_id})

    return render(request, 'booking.html', {'form': form})

@login_required(login_url='login')



def profile(request):
    bookings = Booking.objects.filter(user=request.user)

    return render(request, 'profile.html', {
        'bookings': bookings
    })



@login_required(login_url='login')


def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=profile)

    return render(request, 'edit_profile.html', {
        'form': form
    })

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Destination, Service, Booking, ServiceBooking

# List all destinations
def destinations_list(request):
    destinations = Destination.objects.all()
    return render(request, 'destinations.html', {'destinations': destinations})

# Destination detail
def destination_detail(request, pk):
    destination = get_object_or_404(Destination, pk=pk)
    return render(request, 'destination.html', {'destination': destination})

# Normal services page
def services_page(request):
    services = Service.objects.all()
    return render(request, 'services.html', {'services': services})

# Book a service
@login_required
def book_service(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    ServiceBooking.objects.create(user=request.user, service=service)
    return redirect('profile')

# Profile page
@login_required
def profile_view(request):
    bookings = Booking.objects.filter(user=request.user)
    service_bookings = ServiceBooking.objects.filter(user=request.user)
    return render(request, 'profile.html', {
        'bookings': bookings,
        'service_bookings': service_bookings
    })

