# monitor/views.py
import json
from datetime import timedelta
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib import messages
from django.db.models import Count, Q
from .models import Device, StatusLog
from .forms import DeviceForm, StatusLogForm


# ── 대시보드 ──────────────────────────────────────────────────
def dashboard(request):
    devices     = Device.objects.all()
    total       = devices.count()
    logs_latest = {}
    for d in devices:
        log = d.logs.first()
        if log:
            logs_latest[d.id] = log.status

    normal_cnt  = sum(1 for s in logs_latest.values() if s == 'normal')
    warning_cnt = sum(1 for s in logs_latest.values() if s == 'warning')
    danger_cnt  = sum(1 for s in logs_latest.values() if s == 'danger')

    # 최근 7일 상태별 건수
    today  = timezone.localdate()
    labels = [(today - timedelta(days=i)).strftime('%m/%d') for i in range(6, -1, -1)]
    chart_data = {'labels': labels, 'normal': [], 'warning': [], 'danger': []}
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        qs  = StatusLog.objects.filter(logged_at__date=day)
        chart_data['normal'].append(qs.filter(status='normal').count())
        chart_data['warning'].append(qs.filter(status='warning').count())
        chart_data['danger'].append(qs.filter(status='danger').count())

    recent_logs = StatusLog.objects.select_related('device').order_by('-logged_at')[:10]

    return render(request, 'monitor/dashboard.html', {
        'total': total, 'normal_cnt': normal_cnt,
        'warning_cnt': warning_cnt, 'danger_cnt': danger_cnt,
        'chart_data': json.dumps(chart_data),
        'recent_logs': recent_logs,
    })


# ── 로그 목록 ──────────────────────────────────────────────────
def log_list(request):
    qs = StatusLog.objects.select_related('device').all()

    device_id = request.GET.get('device')
    status    = request.GET.get('status')
    date_from = request.GET.get('date_from')
    date_to   = request.GET.get('date_to')
    keyword   = request.GET.get('keyword', '').strip()

    if device_id:
        qs = qs.filter(device_id=device_id)
    if status:
        qs = qs.filter(status=status)
    if date_from:
        qs = qs.filter(logged_at__date__gte=date_from)
    if date_to:
        qs = qs.filter(logged_at__date__lte=date_to)
    if keyword:
        qs = qs.filter(Q(device__name__icontains=keyword) | Q(memo__icontains=keyword))

    return render(request, 'monitor/log_list.html', {
        'logs': qs, 'devices': Device.objects.all(),
        'status_choices': StatusLog.STATUS_CHOICES,
        'filters': request.GET,
    })


# ── 로그 추가 ──────────────────────────────────────────────────
def log_create(request):
    form = StatusLogForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, '로그가 추가되었습니다.')
        return redirect('log_list')
    return render(request, 'monitor/log_form.html', {'form': form, 'title': '로그 추가'})


# ── 로그 수정 ──────────────────────────────────────────────────
def log_update(request, pk):
    log  = get_object_or_404(StatusLog, pk=pk)
    form = StatusLogForm(request.POST or None, instance=log)
    if form.is_valid():
        form.save()
        messages.success(request, '로그가 수정되었습니다.')
        return redirect('log_list')
    return render(request, 'monitor/log_form.html', {'form': form, 'title': '로그 수정'})


# ── 로그 삭제 ──────────────────────────────────────────────────
def log_delete(request, pk):
    log = get_object_or_404(StatusLog, pk=pk)
    if request.method == 'POST':
        log.delete()
        messages.success(request, '로그가 삭제되었습니다.')
        return redirect('log_list')
    return render(request, 'monitor/log_confirm_delete.html', {'obj': log, 'type': '로그'})


# ── 장비 목록 ──────────────────────────────────────────────────
def device_list(request):
    devices = Device.objects.annotate(log_count=Count('logs'))
    return render(request, 'monitor/device_list.html', {'devices': devices})


# ── 장비 추가 ──────────────────────────────────────────────────
def device_create(request):
    form = DeviceForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, '장비가 등록되었습니다.')
        return redirect('device_list')
    return render(request, 'monitor/device_form.html', {'form': form, 'title': '장비 등록'})


# ── 장비 수정 ──────────────────────────────────────────────────
def device_update(request, pk):
    device = get_object_or_404(Device, pk=pk)
    form   = DeviceForm(request.POST or None, instance=device)
    if form.is_valid():
        form.save()
        messages.success(request, '장비 정보가 수정되었습니다.')
        return redirect('device_list')
    return render(request, 'monitor/device_form.html', {'form': form, 'title': '장비 수정'})


# ── 장비 삭제 ──────────────────────────────────────────────────
def device_delete(request, pk):
    device = get_object_or_404(Device, pk=pk)
    if request.method == 'POST':
        device.delete()
        messages.success(request, '장비가 삭제되었습니다.')
        return redirect('device_list')
    return render(request, 'monitor/log_confirm_delete.html', {'obj': device, 'type': '장비'})
