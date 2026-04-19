# monitor/management/commands/seed_data.py
import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from monitor.models import Device, StatusLog


class Command(BaseCommand):
    help = '샘플 장비 5개, 로그 50개 생성'

    def handle(self, *args, **kwargs):
        devices_data = [
            ('웹서버-01',   'server', '서울 IDC A동 3F'),
            ('DB서버-02',   'server', '서울 IDC A동 4F'),
            ('라우터-01',   'router', '서울 IDC 네트워크실'),
            ('온도센서-01', 'sensor', '부산 IDC 서버실'),
            ('백업서버-01', 'other',  '판교 DR센터 1F'),
        ]

        devices = []
        for name, dtype, loc in devices_data:
            d, _ = Device.objects.get_or_create(name=name, defaults={'device_type': dtype, 'location': loc})
            devices.append(d)
        self.stdout.write(f'장비 {len(devices)}개 생성/확인 완료')

        StatusLog.objects.all().delete()
        now = timezone.now()
        count = 0
        for i in range(50):
            device     = random.choice(devices)
            cpu        = round(random.uniform(20, 98), 1)
            memory     = round(random.uniform(20, 95), 1)
            logged_at  = now - timedelta(hours=random.randint(0, 168))
            memo_list  = ['', '정기 점검', '부하 증가 감지', '임계값 초과', '정상 복구', '']
            StatusLog.objects.create(
                device=device, cpu_usage=cpu, memory_usage=memory,
                memo=random.choice(memo_list), logged_at=logged_at,
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(f'로그 {count}개 생성 완료!'))
