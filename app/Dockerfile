FROM python:3.11-slim

# creating non-root user as per requirement
RUN useradd -m -u 1000 appuser && \
    chown -R appuser /app

WORKDIR /app

COPY requirements.txt .

# installing dependencies as root, then switching to non-root user
RUN pip install --no-cache-dir -r requirements.txt && \
    chown -R appuser /app

# copying all application code
COPY . .

# switching to non-root user
USER appuser

EXPOSE 5000

# running the application using gunicorn for better production performance in future
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "main:app"]
