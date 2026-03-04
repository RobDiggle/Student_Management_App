from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def login_page(request):
   return render(request, 'login.html')

def owner_calendar_page(request):
   return render(request, 'owner_calendar_page.html')

def student_calendar_page(request):
   return render(request, 'student_calendar_page.html')

def create_class_page(request):
   return render(request, 'create_class.html')




