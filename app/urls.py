from django.urls import path
from app.views import home_view
from django.shortcuts import render
urlpatterns = [
    path('', home_view, name='home'),

]
