FROM python:3.13-slim

WORKDIR /app

COPY requirements.docker.txt ./requirements.txt

RUN pip install --no-cache-dir -r requirements.txt


COPY labjack_t4.py .
COPY lynxConf.json .

CMD ["python", "labjack_t4.py"]
