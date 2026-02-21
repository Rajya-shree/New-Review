
## **PHASE 5: DOCKERIZATION - DOCUMENTATION**

### **PART 1: Dockerfile (Multi-stage build)**

Create/update your `Dockerfile`:

```dockerfile
# Stage 1: Builder - Install dependencies
FROM python:3.10-slim as builder

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Stage 2: Runtime - Minimal image with only what's needed
FROM python:3.10-slim

WORKDIR /app

# Install runtime dependencies only (no build tools)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Copy Python dependencies from builder
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Copy application code
COPY app/ app/
COPY frontend/ frontend/
COPY requirements.txt .

# Create directories for data persistence
RUN mkdir -p ml_data/feedback

# Expose ports
# 8000 = FastAPI backend
# 8501 = Streamlit frontend
EXPOSE 8000 8501

# Health check for API
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/api/v1/health')" || exit 1

# Default command: Start both services
# For production, run services separately with different containers
CMD ["sh", "-c", "python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 & streamlit run frontend/app.py --server.port=8501 --server.address=0.0.0.0 && wait"]
```

**How it works:**
1. **Stage 1 (Builder)**: Compiles all dependencies in isolation with build tools
2. **Stage 2 (Runtime)**: Copies only compiled dependencies, not build tools → smaller image
3. **Health Check**: Docker automatically monitors container health
4. **Ports**: 8000 (API), 8501 (UI)
5. **CMD**: Starts both services in background

---

### **PART 2: docker-compose.yml**

Create `docker-compose.yml` in your root directory:

```yaml
version: '3.8'

services:
  # FastAPI Backend Service
  api:
    build:
      context: ./resume-screening-engine
      dockerfile: Dockerfile
    container_name: resume-api
    ports:
      - "8000:8000"
    environment:
      - PYTHONUNBUFFERED=1
      - LOG_LEVEL=INFO
    volumes:
      # Persist feedback data across container restarts
      - ./resume-screening-engine/ml_data:/app/ml_data
    healthcheck:
      test: ["CMD", "python", "-c", "import requests; requests.get('http://localhost:8000/api/v1/health')"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    networks:
      - resume-network
    restart: unless-stopped

  # Streamlit Frontend Service
  ui:
    build:
      context: ./resume-screening-engine
      dockerfile: Dockerfile
    container_name: resume-ui
    ports:
      - "8501:8501"
    environment:
      - PYTHONUNBUFFERED=1
      - STREAMLIT_SERVER_PORT=8501
      - STREAMLIT_SERVER_ADDRESS=0.0.0.0
    depends_on:
      api:
        condition: service_healthy
    volumes:
      - ./resume-screening-engine/ml_data:/app/ml_data
    networks:
      - resume-network
    restart: unless-stopped

networks:
  resume-network:
    driver: bridge
```

**How it works:**
1. **Two services**: API and UI run in separate containers (best practice)
2. **Volumes**: `ml_data/` persists across container restarts
3. **Health checks**: API health check prevents UI from starting before API is ready
4. **Networking**: Both containers can communicate via `resume-network`
5. **restart policy**: Auto-restarts if crashes (except manual stop)

