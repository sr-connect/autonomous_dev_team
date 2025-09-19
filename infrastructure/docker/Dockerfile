# Multi-stage Dockerfile for Autonomous Development Team
# Optimized for production deployment with security best practices

# Build stage for React frontend
FROM node:18-alpine AS frontend-build

WORKDIR /app/frontend

# Copy package files
COPY autonomous_dev_team/web/frontend/package*.json ./

# Install dependencies
RUN npm ci --only=production

# Copy source code
COPY autonomous_dev_team/web/frontend/src ./src
COPY autonomous_dev_team/web/frontend/public ./public
COPY autonomous_dev_team/web/frontend/tsconfig.json ./

# Build the React app
RUN npm run build

# Python build stage
FROM python:3.11-slim AS python-build

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Create and use non-root user
RUN groupadd --gid 1000 appuser && \
    useradd --uid 1000 --gid appuser --shell /bin/bash --create-home appuser

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY pyproject.toml ./
RUN pip install --upgrade pip && \
    pip install -e .

# Production stage
FROM python:3.11-slim AS production

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/home/appuser/.local/bin:$PATH" \
    PYTHONPATH="/app:$PYTHONPATH"

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libpq5 \
    curl \
    && rm -rf /var/lib/apt/lists/* \
    && apt-get clean

# Create non-root user
RUN groupadd --gid 1000 appuser && \
    useradd --uid 1000 --gid appuser --shell /bin/bash --create-home appuser

# Set working directory
WORKDIR /app

# Copy Python dependencies from build stage
COPY --from=python-build /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=python-build /usr/local/bin /usr/local/bin

# Copy application code
COPY autonomous_dev_team/ ./autonomous_dev_team/

# Copy built frontend from frontend-build stage
COPY --from=frontend-build /app/frontend/build ./autonomous_dev_team/web/frontend/build

# Copy configuration files
COPY pyproject.toml ./
COPY .env.example .env

# Create necessary directories
RUN mkdir -p /app/logs /app/temp && \
    chown -R appuser:appuser /app

# Switch to non-root user
USER appuser

# Install Playwright browsers (for QA agent)
RUN python -m playwright install chromium

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/api/health || exit 1

# Expose port
EXPOSE 8000

# Start the application
CMD ["python", "-m", "uvicorn", "autonomous_dev_team.web.backend.main:app", "--host", "0.0.0.0", "--port", "8000"]