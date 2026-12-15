FROM python:3.12-slim
WORKDIR /app
# primero las dependencias: Docker reutiliza esta capa si solo cambia app.py
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]
