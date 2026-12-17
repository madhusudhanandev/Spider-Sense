FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Run as an unprivileged user instead of root.
RUN useradd --system --uid 10001 --no-create-home spidersense
USER 10001
ENV PYTHONDONTWRITEBYTECODE=1

CMD ["sh", "-c", "python -m uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]