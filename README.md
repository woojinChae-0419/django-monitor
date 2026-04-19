# Django 서버 모니터링 웹 애플리케이션

서버/장비 상태 로그를 기록하고 대시보드로 시각화하는 Django 웹앱

## 기술 스택
- Python 3.12 + Django 6.0
- SQLite3, Bootstrap 5.3 Dark, Chart.js 4.4

## 설치 및 실행

```bash
# 1. 의존성 설치
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 2. DB 초기화
python manage.py migrate

# 3. 관리자 계정 생성
python manage.py createsuperuser
# → 아이디: admin / 비번: admin1234

# 4. 샘플 데이터 생성
python manage.py seed_data

# 5. 서버 실행
python manage.py runserver 0.0.0.0:8000
```

## 접속 URL
- 대시보드: http://localhost:8000
- 로그 목록: http://localhost:8000/logs/
- 장비 관리: http://localhost:8000/devices/
- 관리자:   http://localhost:8000/admin/

## 상태 판정 기준
| 상태 | 조건 |
|------|------|
| 위험 | CPU ≥ 90% 또는 MEM ≥ 90% |
| 경고 | CPU ≥ 70% 또는 MEM ≥ 70% |
| 정상 | 그 외 |
