FROM python:latest

COPY check_schedule.py .
COPY requirements.txt .
COPY token.json .

RUN pip install -r requirements.txt 

CMD ["python", "check_schedule.py"]
