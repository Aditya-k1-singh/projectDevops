from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Produce, Vehicle
from .forms import ProduceForm, VehicleForm
from django.shortcuts import get_object_or_404
from .models import Booking, Vehicle, Produce
from .forms import BookingForm
from django.contrib.auth import login
from .forms import CustomUserCreationForm

def home(request):
    return render(request, 'core/home.html')


@login_required
def dashboard(request):
    user = request.user
    if user.role == 'farmer':
        produce_list = Produce.objects.filter(farmer=user)
        form = ProduceForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
            produce = form.save(commit=False)
            produce.farmer = user
            produce.save()
            return redirect('dashboard')
        return render(request, 'core/dashboard_farmer.html', {'form': form, 'produces': produce_list})

    elif user.role == 'transporter':
        vehicle_list = Vehicle.objects.filter(transporter=user)
        form = VehicleForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.transporter = user
            vehicle.save()
            return redirect('dashboard')
        return render(request, 'core/dashboard_transporter.html', {'form': form, 'vehicles': vehicle_list})
    else:
        return render(request, 'core/home.html')


@login_required
def find_matches(request):
    user = request.user

    # Farmer sees transporters
    if user.role == 'farmer':
        farmer_produce = Produce.objects.filter(farmer=user)
        matches = Vehicle.objects.none()

        if farmer_produce.exists():
            last_produce = farmer_produce.last()
            matches = Vehicle.objects.filter(
                Q(route__icontains=last_produce.destination)
                | Q(route__icontains=last_produce.pickup_location)
            )

        return render(request, 'core/find_matches.html', {
            'role': 'farmer',
            'matches': matches,
            'produce': last_produce if farmer_produce.exists() else None
        })

    # Transporter sees farmers
    elif user.role == 'transporter':
        transporter_vehicle = Vehicle.objects.filter(transporter=user)
        matches = Produce.objects.none()

        if transporter_vehicle.exists():
            last_vehicle = transporter_vehicle.last()
            matches = Produce.objects.filter(
                Q(destination__icontains=last_vehicle.route)
                | Q(pickup_location__icontains=last_vehicle.route)
            )

        return render(request, 'core/find_matches.html', {
            'role': 'transporter',
            'matches': matches,
            'vehicle': last_vehicle if transporter_vehicle.exists() else None
        })
    else:
        return redirect('home')
    
@login_required
def book_transport(request, produce_id, vehicle_id):
    produce = get_object_or_404(Produce, id=produce_id)
    vehicle = get_object_or_404(Vehicle, id=vehicle_id)
    transporter = vehicle.transporter
    farmer = produce.farmer

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.farmer = farmer
            booking.transporter = transporter
            booking.produce = produce
            booking.vehicle = vehicle
            booking.save()
            return redirect('dashboard')
    else:
        form = BookingForm()

    return render(request, 'core/book_transport.html', {
        'form': form,
        'produce': produce,
        'vehicle': vehicle
    })

@login_required
def create_booking(request, transporter_id, produce_id):
    transporter = get_object_or_404(settings.AUTH_USER_MODEL, id=transporter_id)
    produce = get_object_or_404(Produce, id=produce_id)
    form = BookingForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        booking = form.save(commit=False)
        booking.farmer = request.user
        booking.transporter = transporter
        booking.produce = produce
        booking.save()
        return redirect('my_bookings')
    return render(request, 'core/create_booking.html', {'form': form, 'transporter': transporter, 'produce': produce})


@login_required
def my_bookings(request):
    if request.user.role == 'farmer':
        bookings = Booking.objects.filter(farmer=request.user)
    else:
        bookings = Booking.objects.filter(transporter=request.user)
    return render(request, 'core/my_bookings.html', {'bookings': bookings})


@login_required
def update_booking_status(request, booking_id, status):
    booking = get_object_or_404(Booking, id=booking_id)
    if request.user.role == 'transporter' and booking.transporter == request.user:
        booking.status = status
        booking.save()
    return redirect('my_bookings')


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # auto login after registration
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})
    
