# monitor/forms.py
from django import forms
from .models import Device, StatusLog


class DeviceForm(forms.ModelForm):
    class Meta:
        model  = Device
        fields = ['name', 'device_type', 'location']
        widgets = {
            'name':        forms.TextInput(attrs={'class': 'form-control'}),
            'device_type': forms.Select(attrs={'class': 'form-select'}),
            'location':    forms.TextInput(attrs={'class': 'form-control'}),
        }


class StatusLogForm(forms.ModelForm):
    class Meta:
        model  = StatusLog
        fields = ['device', 'cpu_usage', 'memory_usage', 'memo', 'logged_at']
        widgets = {
            'device':       forms.Select(attrs={'class': 'form-select'}),
            'cpu_usage':    forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0', 'max': '100'}),
            'memory_usage': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1', 'min': '0', 'max': '100'}),
            'memo':         forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'logged_at':    forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk and self.instance.logged_at:
            self.initial['logged_at'] = self.instance.logged_at.strftime('%Y-%m-%dT%H:%M')
