FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    make \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install UV
RUN pip install uv

# Set working directory
WORKDIR /workspace

# Copy workspace files
COPY . .

# Install dependencies
RUN uv sync

# Set up development environment
RUN chmod +x scripts/*.py

# Default command
CMD ["bash"]
