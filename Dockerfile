
# Use official Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy project files
COPY . .

# Install Flask
RUN pip install --no-cache-dir flask

# Expose Flask port
EXPOSE 5000

# Run Flask application
CMD ["python", "app.py"]
