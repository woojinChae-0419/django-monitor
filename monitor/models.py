# monitor/models.py
from django.db import models
from django.utils import timezone


class Device(models.Model):
    TYPE_CHOICES = [
        ('server',  '서버'),
        ('router',  '라우터'),
        ('sensor',  '센서'),
        ('other',   '기타'),
    ]
    name        = models.CharField(max_length=100, verbose_name='장비명')
    device_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='server', verbose_name='장비 유형')
    location    = models.CharField(max_length=200, verbose_name='설치 위치')
    created_at  = models.DateTimeField(default=timezone.now, verbose_name='등록일')

    class Meta:
        verbose_name = '장비'
        verbose_name_plural = '장비 목록'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class StatusLog(models.Model):
    STATUS_CHOICES = [
        ('normal',  '정상'),
        ('warning', '경고'),
        ('danger',  '위험'),
    ]
    device       = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='logs', verbose_name='장비')
    cpu_usage    = models.FloatField(verbose_name='CPU 사용률 (%)')
    memory_usage = models.FloatField(verbose_name='메모리 사용률 (%)')
    status       = models.CharField(max_length=10, choices=STATUS_CHOICES, verbose_name='상태')
    memo         = models.TextField(blank=True, verbose_name='메모')
    logged_at    = models.DateTimeField(default=timezone.now, verbose_name='기록 시각')

    class Meta:
        verbose_name = '상태 로그'
        verbose_name_plural = '상태 로그 목록'
        ordering = ['-logged_at']

    def __str__(self):
        return f'{self.device.name} [{self.get_status_display()}] {self.logged_at:%Y-%m-%d %H:%M}'

    def save(self, *args, **kwargs):
        self.status = self._calc_status()
        super().save(*args, **kwargs)

    def _calc_status(self):
        if self.cpu_usage >= 90 or self.memory_usage >= 90:
            return 'danger'
        if self.cpu_usage >= 70 or self.memory_usage >= 70:
            return 'warning'
        return 'normal'

    @property
    def status_badge(self):
        return {
            'normal':  ('success', '정상'),
            'warning': ('warning', '경고'),
            'danger':  ('danger',  '위험'),
        }.get(self.status, ('secondary', self.status))
