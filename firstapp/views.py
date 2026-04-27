from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def display(request):
    obj = HttpResponse('We are learning django!!!!')
    return obj
def practice(request):
    obj = HttpResponse('We are practicing dailyyyy!!!!')
    return obj