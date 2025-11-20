from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('find-matches/', views.find_matches, name='find_matches'),
    path('booking/<int:transporter_id>/<int:produce_id>/', views.create_booking, name='create_booking'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('booking-status/<int:booking_id>/<str:status>/', views.update_booking_status, name='update_booking_status'),
    path('book-transport/<int:produce_id>/<int:vehicle_id>/', views.book_transport, name='book_transport'),

]