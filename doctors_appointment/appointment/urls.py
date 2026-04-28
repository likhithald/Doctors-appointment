from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('doctors/', views.home, name='doctor_list'),
    path('doctor/<int:doctor_id>/', views.doctor_profile, name='doctor_profile'),
    path('new/', views.new_appointment, name='new_appointment'),
    path('appointments/', views.index, name='index'),
    path('appointment/<int:appointment_id>/', views.appointment_detail, name='appointment_detail'),
    path('appointment/<int:appointment_id>/edit/', views.edit_appointment, name='edit_appointment'),
    path('appointment/<int:appointment_id>/delete/', views.delete_appointment, name='delete_appointment'),
    path('manage/doctors/', views.manage_doctors, name='manage_doctors'),
    path('accounts/', include('allauth.urls')),
]
