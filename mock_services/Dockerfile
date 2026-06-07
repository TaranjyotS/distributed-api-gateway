FROM python:3.11-slim
WORKDIR /service
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY user_service.py .
EXPOSE 9001
CMD ["uvicorn", "user_service:app", "--host", "0.0.0.0", "--port", "9001"]
