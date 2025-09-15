from . import views
from django.urls import path
from django.contrib.auth import views as auth_views
from django.urls import path,include
from .views import instructor_hours_view

urlpatterns = [
    path('', views.index, name='index'),
    path('support/', views.support, name='support'),
    path('timetable/', views.timetable_view, name='timetable'),
    path('dashboard/', instructor_hours_view, name='instructor_hours_dashboard'),
 
]

