FROM python:3.12-slim
WORKDIR /app
COPY health.py .
USER 10001:10001
EXPOSE 8080
HEALTHCHECK --interval=15s --timeout=3s CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/live', timeout=2).close()"]
CMD ["python", "health.py"]
