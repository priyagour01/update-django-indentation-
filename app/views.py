from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(req):
    if req.method =='GET':
        return HttpResponse("Hello, Welcome to Django! indentation is working properly.")
    
# def home(request):
# if request.method == 'GET':
#     return HttpResponse("Hello")   # error