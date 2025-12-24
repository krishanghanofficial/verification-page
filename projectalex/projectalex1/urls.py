from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('', views.signup, name='signup'),
    path('verify/', views.verify, name='verify'),
    path('resend-code/', views.resend_code, name='resend_code'),

    # Login / Logout
    path('signin/', views.signin, name='signin'),
    path('signout/', views.signout, name='signout'),

    # Password reset
    path('password-reset/', views.password_reset_request, name='password_reset'),
    path('password-reset-confirm/', views.password_reset_confirm, name='password_reset_confirm'),

    # Protected page
    path('home/', views.home, name='home'),
]
