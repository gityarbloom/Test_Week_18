FROM python:3.11

WORKDIR /app

COPY requirements.txt .

COPY data/border_alerts.json data/

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "main.py"]