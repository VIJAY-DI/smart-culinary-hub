# Use an official lightweight Python runtime as a parent image
FROM python:3.10-slim

# Set the working directory inside the container container
WORKDIR /app

# Copy the requirements file first to leverage Docker cache tracking
COPY requirements.txt .

# Force a clean install of modern dependencies inside the container
RUN pip install --no-cache-dir Flask==2.2.5 Werkzeug==2.2.3 Jinja2==3.1.2

# Copy the rest of your application code into the container
COPY . .

# Expose port 5000 for network routing access
EXPOSE 5000

# Run the backend engine when the container launches
CMD ["python", "app.py"]