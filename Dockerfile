FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements first for better Docker caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app.py .

# Create non-root user for security
RUN adduser --disabled-password --gecos '' demo
USER demo

# Expose port 8080 (not 5000 due to macOS conflict)
EXPOSE 8080

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8080/health')"

# Run the vulnerable web application
CMD ["python", "app.py"]
