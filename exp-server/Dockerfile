FROM python:3.11-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
COPY server.py /app/server.py

RUN chmod +x /app/server.py

EXPOSE 8082

CMD ["python3", "server.py"]
