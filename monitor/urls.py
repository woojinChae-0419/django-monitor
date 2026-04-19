# monitor/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('',                     views.dashboard,     name='dashboard'),
    path('logs/',                views.log_list,      name='log_list'),
    path('logs/add/',            views.log_create,    name='log_create'),
    path('logs/<int:pk>/edit/',  views.log_update,    name='log_update'),
    path('logs/<int:pk>/delete/',views.log_delete,    name='log_delete'),
    path('devices/',             views.device_list,   name='device_list'),
    path('devices/add/',         views.device_create, name='device_create'),
    path('devices/<int:pk>/edit/',   views.device_update, name='device_update'),
    path('devices/<int:pk>/delete/', views.device_delete, name='device_delete'),
]
