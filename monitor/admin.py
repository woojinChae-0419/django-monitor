# monitor/admin.py
from django.contrib import admin
from .models import Device, StatusLog


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display  = ('name', 'device_type', 'location', 'created_at')
    list_filter   = ('device_type',)
    search_fields = ('name', 'location')


@admin.register(StatusLog)
class StatusLogAdmin(admin.ModelAdmin):
    list_display  = ('device', 'cpu_usage', 'memory_usage', 'status', 'logged_at')
    list_filter   = ('status', 'device')
    search_fields = ('device__name', 'memo')
    date_hierarchy = 'logged_at'
