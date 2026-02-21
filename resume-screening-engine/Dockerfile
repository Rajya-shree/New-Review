# Multi-platform Docker image for Resume Screening Engine
# Supports: Linux (AMD64/ARM64), macOS (Intel/Apple Silicon), Windows

# ============================================================================
# Stage 1: Builder - Compile dependencies
# ============================================================================
FROM python:3.10-slim as builder

# Set environment variables for build optimization
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Install build dependencies (needed for compiling C extensions)
# This layer is platform-aware thanks to docker buildx
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    g++ \
    libssl-dev \
    libffi-dev \
    python3-dev && \
    rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
# CRITICAL: Install without --user flag to avoid path issues in multi-stage builds
# This installs to /usr/local/lib/python3.10/site-packages/ which is in default PYTHONPATH
COPY requirements.txt .
RUN pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir packaging>=21.0 click>=8.0 && \
    pip install --no-cache-dir -r requirements.txt

# ============================================================================
# Stage 2: Runtime - Minimal production image
# ============================================================================
FROM python:3.10-slim

# Build arguments for platform detection (automatically set by docker buildx)
ARG BUILDPLATFORM
ARG TARGETPLATFORM

# Set metadata labels
LABEL maintainer="Resume Screening Engine"
LABEL description="Multi-platform Resume Screening Engine API & UI"
LABEL platform.build="${BUILDPLATFORM}"
LABEL platform.target="${TARGETPLATFORM}"

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONPATH=/app:$PYTHONPATH

WORKDIR /app

# Install runtime dependencies only (minimal footprint)
# Install curl for health checks (works on all platforms)
# Install libgomp1 for OpenMP support (needed for some ML libraries)
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
    libgomp1 \
    curl \
    ca-certificates && \
    rm -rf /var/lib/apt/lists/*

# Copy compiled Python packages from builder stage
# CRITICAL: Even though packages install to /usr/local in builder,
# we must COPY them to the runtime stage because each FROM creates a new container!
# Multi-stage builds do NOT share filesystem by default
COPY --from=builder /usr/local/lib/python3.10/site-packages /usr/local/lib/python3.10/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY app/ app/
COPY frontend/ frontend/
COPY requirements.txt .

# Create directories for ML data persistence
RUN mkdir -p ml_data/feedback

# Expose ports for API (8000) and UI (8501)
EXPOSE 8000 8501

# Health check - uses curl instead of Python for reliability
# This works across all platforms without dependency on requests library
HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD curl -f http://localhost:8000/api/v1/health || exit 1

# ============================================================================
# Startup Command - Default to API (can be overridden in docker-compose)
# ============================================================================
# Default: Run FastAPI server on port 8000
# Note: docker-compose will override this for the UI service
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]