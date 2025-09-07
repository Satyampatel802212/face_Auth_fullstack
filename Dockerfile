FROM python:3.10-slim
RUN apt-get update && apt-get install -y build-essential cmake libglib2.0-0 libsm6 libxrender1 libxext6 && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt /app/requirements.txt
RUN pip install --upgrade pip
RUN pip install -r /app/requirements.txt
COPY backend /app
COPY frontend /app/frontend
EXPOSE 5000
ENV FLASK_APP=app.py
CMD ["python", "app.py"]
