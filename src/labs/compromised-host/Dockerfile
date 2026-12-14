FROM python:3.12-slim

WORKDIR /app
COPY host.py .
USER 10001:10001
ENTRYPOINT ["python", "-B", "host.py"]
CMD ["--scenario", "ransomware", "--show"]
