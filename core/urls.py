from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('services/', views.services_list, name='services'),
    path('service/<slug:slug>/', views.service_detail, name='service_detail'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('verify-email/<str:uidb64>/<str:token>/', views.verify_email, name='verify_email'),
    path('booking/', views.booking_view, name='booking'),
    path('booking/cancel/<str:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('reviews/', views.reviews_view, name='reviews'),
    path('pro/dashboard/', views.pro_dashboard, name='pro_dashboard'),
    path('pro/update-status/', views.pro_update_status, name='pro_update_status'),
    path('api/sub-services/<slug:service_slug>/', views.api_sub_services, name='api_sub_services'),
]
