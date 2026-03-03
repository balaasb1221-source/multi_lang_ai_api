# Use Ubuntu 22.04
FROM ubuntu:22.04

# Avoid interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Install essential tools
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
    r-base \
    && rm -rf /var/lib/apt/lists/*

# Install Kotlin compiler
RUN wget https://github.com/JetBrains/kotlin/releases/download/v1.9.0/kotlin-compiler-1.9.0.zip \
    && unzip kotlin-compiler-1.9.0.zip -d /opt/ \
    && rm kotlin-compiler-1.9.0.zip \
    && ln -s /opt/kotlinc/bin/kotlinc /usr/local/bin/kotlinc

# Set working directory
WORKDIR /app

# Copy project files
COPY . /app

# Install Python dependencies
RUN if [ -f requirements.txt ]; then pip3 install -r requirements.txt; fi

# Expose API port
EXPOSE 10000

# Run FastAPI using Uvicorn
CMD ["python3", "-m", "uvicorn", "server:app", "--host", "0.0.0.0", "--port", "10000"]