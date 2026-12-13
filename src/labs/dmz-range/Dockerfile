FROM python:3.12-slim

WORKDIR /app
COPY api.py gateway.py ./
USER 10001:10001

CMD ["python", "-u", "api.py"]
