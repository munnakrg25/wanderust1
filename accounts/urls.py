from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
 
    # path('destinations/', views.destinations, name='destinations'),
    # path('booking/', views.booking, name='booking'),
    # path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit-profile'),
    path('logout/', views.user_logout, name='logout'),
    
    path('destinations/', views.destinations_list, name='destinations_list'),
    path('destination/<int:pk>/', views.destination_detail, name='destination_detail'),
    path('services/', views.services_page, name='services_page'),
    path('book-service/<int:service_id>/', views.book_service, name='book_service'),
    path('profile/', views.profile_view, name='profile'),

    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
   
]