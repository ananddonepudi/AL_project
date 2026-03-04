FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

EXPOSE 8000

# Run with Gunicorn (better for production than Flask dev server)
CMD ["gunicorn", "-b", "0.0.0.0:8000", "app:app", "--workers", "2"]
