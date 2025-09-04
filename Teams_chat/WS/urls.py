from django.contrib import admin
from django.urls import path
from .views import register_user, check_user

urlpatterns = [
    path('Register/',register_user),
    path('Check/',check_user)
]