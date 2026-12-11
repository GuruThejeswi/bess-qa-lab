FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY bess/ bess/
COPY run_check.py .

ENTRYPOINT ["python", "run_check.py"]