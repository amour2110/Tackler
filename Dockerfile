# Task Tackler - Multi-stage Docker build
FROM python:3.11-slim as base

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose ports
EXPOSE 8000 8501

# Create a startup script
RUN echo '#!/bin/bash\n\
if [ "$1" = "streamlit" ]; then\n\
    echo "Starting Streamlit app..."\n\
    streamlit run streamlit_app.py --server.port=8501 --server.address=0.0.0.0\n\
elif [ "$1" = "backend" ]; then\n\
    echo "Starting FastAPI backend..."\n\
    python backend.py\n\
else\n\
    echo "Starting both applications..."\n\
    python backend.py &\n\
    sleep 2\n\
    streamlit run streamlit_app.py --server.port=8501 --server.address=0.0.0.0\n\
fi' > /app/start.sh && chmod +x /app/start.sh

# Default command
CMD ["/app/start.sh", "all"]
