FROM apache/airflow:3.1.6

COPY requirements.txt /requirements.txt

RUN pip install --no-cache-dir -r /requirements.txt

# 보통 pip는 다음에 또 설치할까 봐 다운로드 받은 설치 파일(.whl 등)을 임시 폴더(캐시)에 저장
# 하지만 도커 이미지는 한 번 만들면 끝, 굳이 캐시를 남겨서 이미지 용량을 뚱뚱하게 만들 필요가 없음.
# 그래서 "설치만 하고 껍데기는 버려"라고 명령해서 용량을 줄이는 옵션.