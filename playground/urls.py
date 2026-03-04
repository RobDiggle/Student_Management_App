from django.urls import path
from . import views

# URLConf
urlpatterns = [
    path('login/', views.login_page),
    path('owner_calendar_page/', views.owner_calendar_page),
    path('student_calendar_page/', views.student_calendar_page),
    path('create_class/', views.create_class_page)
]



