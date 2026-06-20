from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import *


#----------------------Home Section --------------------------

def HomePage(request):
    return render(request, 'pages/home.html')



#----------------------Authentication Section --------------------------

def RegPage(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        name = request.POST.get('name')
        name = request.POST.get('name')
    return render(request, 'auth/registration.html')














# Create your views here.
