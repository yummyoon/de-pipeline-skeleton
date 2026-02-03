# Data Engineering Pipeline Skeleton

데이터 엔지니어링 파이프라인 프로젝트를 위한 스켈레톤 구조입니다.

## 프로젝트 구조

```
.
├── airflow/
│   └── dags/                 # Airflow DAG 정의
├── spark/
│   └── jobs/                 # Spark 작업 스크립트
├── data/
│   ├── raw/                  # 원본 데이터
│   └── processed/            # 처리된 데이터
├── docker-compose.yaml       # Docker Compose 설정
├── Dockerfile                # Airflow 커스텀 이미지
└── requirements.txt          # Python 의존성
```

## 시작하기

### 요구사항
- Docker & Docker Compose
- Python 3.10+

### 설치 및 실행

1. 환경 변수 설정
```bash
cp .env.example .env  # 필요시
```

2. Docker Compose 실행
```bash
docker-compose up -d
```

3. Airflow UI 접속
- URL: http://localhost:8080
- Default Username: `airflow`
- Default Password: `airflow`

## 구성 요소

- **Airflow**: 워크플로우 오케스트레이션
- **Spark**: 데이터 처리
- **PostgreSQL**: 메타데이터 저장소
- **Redis**: Celery 메시지 브로커

## 주요 파일

- `airflow/dags/`: DAG 정의 파일
- `spark/jobs/`: Spark 작업 스크립트
- `data/`: 데이터 저장소

## 환경 설정

`.env` 파일에서 다음을 설정할 수 있습니다:
- `AIRFLOW_UID`: Airflow 사용자 ID
- `_AIRFLOW_WWW_USER_PASSWORD`: Airflow 웹 UI 비밀번호

## License

Apache License 2.0
