FROM python:3.12-slim

WORKDIR /app
COPY app.py .
USER 10001:10001
EXPOSE 8000
ENTRYPOINT ["python", "-B", "app.py"]
CMD ["--host", "0.0.0.0", "--port", "8000", "--mode", "practice"]
