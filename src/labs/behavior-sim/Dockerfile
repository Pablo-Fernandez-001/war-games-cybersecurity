FROM python:3.12-slim

WORKDIR /app
COPY simulator.py .
USER 10001:10001
ENTRYPOINT ["python", "-B", "simulator.py"]
CMD ["--role", "blue", "--stage", "D4"]
