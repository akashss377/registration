
from django.urls import path
from registrationApp import views

urlpatterns = [
    path('',views.register),
]
