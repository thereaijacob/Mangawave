FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY tests/ ./tests/

CMD ["sh", "-c", "echo 'Hello from Manga Flow!' && python -m pytest -v"]

# CMD ["python", "-c", "print('Hello from the CSY3056 AS1 Docker scaffold. You must adapt this Dockerfile for your own Python component.')"]s