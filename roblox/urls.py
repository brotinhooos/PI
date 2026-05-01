
from django.contrib import admin
from django.urls import path,include
from django.shortcuts import render
from .views import list

app_name = 'roblox'
urlpatterns = [
    path('',list,name='list'),
]
