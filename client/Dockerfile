FROM python:3.11-slim

WORkDIR /app

COPY requirements.txt
RUN pip install --noc-cache-dir -r requirements.txt

COPY client.py .

CMD["python", "-u", "client.py"]
