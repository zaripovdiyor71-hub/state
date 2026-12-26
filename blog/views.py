from django.shortcuts import render
from .models import car

def HomePage(request):
    cars = car.object.all()
    return render(request,"index.html",{"cars":cars})

def AloqaPage(request):
    return render(request,"aloqa.html")

def kirishPage(recuest):
    return render(recuest,'kirish.html')

def RoyhatPage(recuest):
    return render(recuest,'royhat.html')
