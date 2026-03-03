# =========================
# Base Image
# =========================
FROM ubuntu:22.04

# Avoid interactive prompts during install
ENV DEBIAN_FRONTEND=noninteractive

# =========================
# Install essential tools
# =========================
RUN apt-get update && apt-get install -y \
    curl wget git unzip software-properties-common \
    build-essential \
    vim nano sudo \
    python3 python3-pip \
    openjdk-17-jdk \
    gcc g++ \
    php-cli \
    nodejs npm \
    golang-go \
    kotlin \
    rustc cargo \
    r-base \
    && rm -rf /var/lib/apt/lists/*

# =========================
# Set working directory
# =========================
WORKDIR /app

# =========================
# Copy project files
# =========================
COPY . /app

# =========================
# Install Python dependencies
# =========================
RUN if [ -f requirements.txt ]; then pip3 install --no-cache-dir -r requirements.txt; fi

# =========================
# Expose API port
# =========================
EXPOSE 10000

# =========================
# Start the FastAPI server
# =========================
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "10000"]