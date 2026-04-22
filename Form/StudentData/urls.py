from django.contrib import admin
from django.urls import path
from StudentData import views

urlpatterns = [
    path("", views.Home , name="Home"),
]