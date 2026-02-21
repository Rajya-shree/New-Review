
# Intelligent Resume Screening Engine

---

##  Quick Start

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/intelligent-resume-screening-engine.git
cd intelligent-resume-screening-engine

# Build and start with Docker Compose
docker-compose up --build

# Access:
# API:  http://localhost:8000
# UI:   http://localhost:8501
# Docs: http://localhost:8000/docs
```

### Option 2: Local Development

```bash
# Navigate to project
cd resume-screening-engine

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Terminal 1: Start Backend API
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Terminal 2: Start Frontend UI
cd frontend
streamlit run app.py

# Access:
# API:  http://127.0.0.1:8000
# UI:   http://localhost:8501
# Docs: http://127.0.0.1:8000/docs
```

---

##  What It Does

Resume Screening Engine automatically:

 **Parses resumes** (PDF/DOCX)
 **Extracts skills, experience, education**
 **Matches against job descriptions**
 **Scores candidates** (0-100%)
 **Ranks candidates** deterministically
 **Generates explanations** for each match
 **Provides confidence metrics**

### Scoring Breakdown

```
Overall Score = 
  40% Skills Match +
  25% Experience Level +
  15% Education Match +
  20% Keywords Found
```

---

##  Installation

### Prerequisites

- **Docker & Docker Compose** (for containerized setup)
- **Python 3.10+** (for local development)
- **pip** (Python package manager)
- **2GB RAM minimum** (4GB recommended)

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/intelligent-resume-screening-engine.git
cd intelligent-resume-screening-engine
```

### Step 2: Local Setup (if not using Docker)

```bash
cd resume-screening-engine

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Install spaCy model (required for NLP)
python -m spacy download en_core_web_sm
```

### Step 3: Verify Installation

```bash
# Test imports
python -c "import app.main; print(' Installation successful')"
```

---

## ▶️ Running the Application

### Method 1: Docker Compose (Recommended for Production)

```bash
# Build images and start services
docker-compose up --build

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Stop and remove volumes (data cleanup)
docker-compose down -v
```

**What happens:**
1. Builds FastAPI backend container
2. Builds Streamlit frontend container
3. Starts API on port 8000
4. Starts UI on port 8501
5. Creates persistent volume for ML data

### Method 2: Docker (Single Container)

```bash
# Build image
docker build -t resume-engine:latest .

# Run container
docker run -p 8000:8000 -p 8501:8501 \
  -v $(pwd)/ml_data:/app/ml_data \
  resume-engine:latest

# Or with background mode
docker run -d \
  --name resume-engine \
  -p 8000:8000 -p 8501:8501 \
  -v $(pwd)/ml_data:/app/ml_data \
  resume-engine:latest

# View logs
docker logs -f resume-engine

# Stop container
docker stop resume-engine
docker rm resume-engine
```

### Method 3: Local Development

```bash
# Terminal 1: Backend API
cd resume-screening-engine
source .venv/bin/activate
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# Terminal 2: Frontend UI
cd resume-screening-engine/frontend
source ../.venv/bin/activate
streamlit run app.py
```

---

## 📚 API Documentation

### Interactive Docs

Automatic OpenAPI documentation available at:

```
http://localhost:8000/docs              # Swagger UI
http://localhost:8000/redoc             # ReDoc (alternative)
```

### Core Endpoints

#### 1. Health Check

```bash
GET /api/v1/health

Response:
{
  "status": "healthy",
  "version": "2.0.0",
  "timestamp": "2026-02-02T10:30:00Z"
}
```

#### 2. Batch Ranking (Main Endpoint)

```bash
POST /api/v1/parse/resumes

Body:
- files: List[File]         # Resume files (PDF/DOCX)
- job_description: str      # Job description text
- role: str (optional)      # Target role (e.g., "Senior Backend Engineer")
- min_experience: float     # Minimum years required (default: 2.0)

Response:
{
  "success": true,
  "ranking_result": [
    {
      "rank": 1,
      "candidate_name": "John Doe",
      "overall_score": 87.5,
      "component_scores": {
        "skills": 90.0,
        "experience": 85.0,
        "education": 80.0,
        "keywords": 88.0
      },
      "confidence": 0.92,
      "strengths": ["Python expert", "10+ years experience"],
      "weaknesses": ["Limited React experience"],
      "gaps": ["Kubernetes not mentioned"],
      "readiness": "Highly Ready",
      "explanation": "Strong match with excellent skills...",
      "detailed_analysis": "..."
    }
  ],
  "metadata": {
    "total_candidates": 5,
    "top_match_score": 87.5,
    "average_score": 72.3,
    "timestamp": "2026-02-02T10:30:00Z",
    "job_requirements": {
      "required_skills": ["Python", "FastAPI", "Docker"],
      "min_experience": 5.0,
      "min_education": 3
    }
  }
```

#### 3. Single Resume Analysis (Legacy)

```bash
POST /api/v1/analyze-resume

Body: multipart/form-data
- file: File                # Single resume file
- job_description: str      # Job description

Response: Match details for single candidate
```

---



### Manual Postman Collection Testing with curl

```bash
# 1. Health check
curl http://localhost:8000/api/v1/health

# 2. Analyze single resume
curl -X POST "http://localhost:8000/api/v1/analyze-resume" \
  -F "file=@resume.pdf" \
  -F "job_description=Senior Backend Engineer with 5+ years experience"

# 3. Batch ranking (multiple resumes)
curl -X POST "http://localhost:8000/api/v1/parse/resumes" \
  -F "files=@resume1.pdf" \
  -F "files=@resume2.pdf" \
  -F "job_description=Senior Backend Engineer with Python expertise" \
  -F "min_experience=5"
```

---

##  Architecture

### System Components

```
┌─────────────────────────────────────────────────────────┐
│           Resume Screening Engine                       │
└─────────────────────────────────────────────────────────┘

FRONTEND (Streamlit)
└── Multi-file upload
└── Score visualization
└── Ranked results table
└── Detailed candidate analysis

API LAYER (FastAPI)
├── /api/v1/health              Health check
├── /api/v1/parse/resume        Single analysis
├── /api/v1/parse/resumes       Batch ranking ⭐
└── /api/v1/match-candidate     Legacy endpoint

BUSINESS LOGIC
├── Parser
│   ├── PDF extraction (pdfplumber)
│   ├── DOCX extraction (docx2txt)
│   └── Text normalization
├── Feature Extraction
│   ├── Skill detection
│   ├── Experience calculation
│   └── Education level mapping
├── Scoring Engine
│   ├── Skill matching (40%)
│   ├── Experience scoring (25%)
│   ├── Education scoring (15%)
│   └── Keyword matching (20%)
├── Ranking Engine
│   ├── Deterministic sorting
│   ├── Tie-breaking logic
│   └── Confidence calculation
└── Explanation Generator
    ├── Dynamic analysis
    ├── Readiness assessment
    └── Missing skills identification

ML LAYER (Ready for Phase 5+)
├── Feedback Collector (JSONL storage)
├── MLModelTrainer (weight adaptation)
└── Embedding Service (Sentence-Transformers)

DATA PERSISTENCE
└── ml_data/feedback/ (feedback records)
```

### Data Flow

```
User uploads resumes
        ↓
[Parser] Extracts text + structure
        ↓
[Feature Extractor] Identifies skills, experience, education
        ↓
[Scoring Engine] Calculates component scores
        ↓
[Ranking Engine] Deterministic ranking with tie-breaking
        ↓
[Explanation Generator] Creates human-readable analysis
        ↓
[API Response] JSON with ranked candidates
        ↓
[Frontend] Displays results in table + detailed view
```

---

##  Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'app'"

**Cause**: Running from wrong directory

**Fix**:
```bash
cd resume-screening-engine
python -m uvicorn app.main:app --reload
```

### Issue: "Port 8000 already in use"

**Fix**:
```bash
# Find process using port
lsof -i :8000

# Kill process
kill -9 <PID>

# Or use different port
python -m uvicorn app.main:app --port 8001
```

### Issue: "CUDA out of memory" (GPU error)

**Fix**: Set CPU-only mode
```bash
export CUDA_VISIBLE_DEVICES=""
python -m uvicorn app.main:app --reload
```

### Issue: Docker build fails

**Fix**:
```bash
# Clear Docker cache
docker system prune -a

# Rebuild
docker-compose up --build --no-cache
```

### Issue: Streamlit not connecting to API

**Fix**: Ensure both services are running
```bash
# Check if API is healthy
curl http://localhost:8000/api/v1/health

# Check Streamlit logs
docker-compose logs ui
```

---

## 📊 Known Limitations

### Performance

- **Capacity**: 10-30 resumes per batch (comfortable limit)
- **Speed**: Sub-30 seconds total processing time
- **PDF size**: 2-3 pages optimal

### Features

- **Single-machine architecture**: No distributed processing
- **Sequential embedding**: Not parallelized (acceptable for current scope)
- **Dormant modules**: Legacy `matching/*` modules not in use

### ML Features (Postponed to Phase 5+)

- **Weight retraining**: Disabled (requires 50-100 feedback samples)
- **Feedback API**: Disabled (will enable when collecting data)

---

## 🔄 Development Workflow

### Local Development

```bash
# 1. Activate virtual environment
source .venv/bin/activate

# 2. Install with dev dependencies
pip install -r requirements.txt

# 3. Run with auto-reload
python -m uvicorn app.main:app --reload

# 4. Run tests
pytest tests/

# 5. Check code quality
flake8 app/
mypy app/
```

### Docker Development

```bash
# Build with development flag
docker build -t resume-engine:dev .

# Run with volume mount (hot reload)
docker run -it \
  -v $(pwd)/app:/app/app \
  -p 8000:8000 \
  resume-engine:dev
```

---

## 📖 API Contract Reference

### Request/Response Formats

**All requests** must include:
- ✅ Resume files (PDF or DOCX)
- ✅ Job description (string, min 50 chars)
- ⚠️ Role (optional, for context)
- ⚠️ Min experience (optional, default 2.0 years)

**All responses** include:
- ✅ success (boolean)
- ✅ ranking_result (list of ranked candidates)
- ✅ metadata (statistics)
- ⚠️ parse_errors (if any files failed)

### Response Codes

| Code | Meaning | Action |
|------|---------|--------|
| 200 | ✅ Success | Use the result |
| 400 | ❌ Bad request | Check parameters |
| 422 | ❌ Validation error | Check file format |
| 500 | ❌ Server error | Check logs |

---

### Getting Help

1. **Check Logs**: `docker-compose logs -f`
2. **Test API**: Visit `http://localhost:8000/docs`
3. **Check Health**: `curl http://localhost:8000/api/v1/health`

### Reporting Issues

Include:
- Docker version: `docker --version`
- Python version: `python --version`
- Full error message
- Steps to reproduce

---

#### **Why Multi-Stage Dockerfile?**

```
Stage 1 (Builder):
  - 500MB image
  - Has: build tools, compilers, development libraries
  - Used only to compile dependencies

Stage 2 (Runtime):
  - 200MB image (60% smaller!)
  - Has: only runtime dependencies, your code
  - What users download
```

**Result**: 60% smaller image → faster downloads, less storage

#### **How docker-compose Works**

```yaml
services:
  api:
    # Build from Dockerfile
    build: ./resume-screening-engine
    # Map container port 8000 → host port 8000
    ports: ["8000:8000"]
    # Keep folder synced between container and host
    volumes: ["./ml_data:/app/ml_data"]
    # Restart if crashes
    restart: unless-stopped

  ui:
    # Same process for UI
    # depends_on ensures API starts first
    depends_on: [api]
```

#### **Launching with Docker Compose**

```bash
# Step 1: Build images
docker-compose build

# Step 2: Start services
docker-compose up

# What happens:
# 1. Creates network "resume-network"
# 2. Starts API container on port 8000
# 3. Health check runs (API must respond)
# 4. Starts UI container on port 8501
# 5. Mounts ml_data/ so feedback persists
```

---

### **PART 5: Postman Collection (Import Guide)**

#### **Step 1: Create Collection File**

Save this as `Resume_Engine_API.postman_collection.json`:

```json
{
  "info": {
    "name": "Resume Screening Engine",
    "description": "API endpoints for resume analysis and ranking",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "item": [
    {
      "name": "1. Health Check",
      "event": [
        {
          "listen": "test",
          "script": {
            "exec": [
              "pm.test('Status code is 200', function() {",
              "  pm.response.to.have.status(200);",
              "});",
              "pm.test('Response has status property', function() {",
              "  var jsonData = pm.response.json();",
              "  pm.expect(jsonData.status).to.equal('healthy');",
              "});"
            ]
          }
        }
      ],
      "request": {
        "method": "GET",
        "header": [],
        "url": {
          "raw": "{{base_url}}/api/v1/health",
          "host": ["localhost"],
          "port": "8000",
          "path": ["api", "v1", "health"]
        }
      }
    },
    {
      "name": "2. Batch Ranking",
      "event": [
        {
          "listen": "test",
          "script": {
            "exec": [
              "pm.test('Status code is 200', function() {",
              "  pm.response.to.have.status(200);",
              "});",
              "pm.test('Response has ranking_result', function() {",
              "  var jsonData = pm.response.json();",
              "  pm.expect(jsonData.success).to.be.true;",
              "  pm.expect(jsonData.ranking_result).to.be.an('array');",
              "});"
            ]
          }
        }
      ],
      "request": {
        "method": "POST",
        "header": [],
        "body": {
          "mode": "formdata",
          "formdata": [
            {
              "key": "job_description",
              "value": "Senior Backend Engineer with 5+ years experience in Python, FastAPI, Docker, and AWS. Must know PostgreSQL and Redis.",
              "type": "text"
            },
            {
              "key": "role",
              "value": "Senior Backend Engineer",
              "type": "text"
            },
            {
              "key": "min_experience",
              "value": "5",
              "type": "text"
            }
          ]
        },
        "url": {
          "raw": "{{base_url}}/api/v1/parse/resumes",
          "host": ["localhost"],
          "port": "8000",
          "path": ["api", "v1", "parse", "resumes"]
        }
      }
    }
  ],
  "variable": [
    {
      "key": "base_url",
      "value": "http://localhost:8000",
      "type": "string"
    }
  ]
}
```

#### **Step 2: Import in Postman**

1. Open Postman
2. Click **File** → **Import**
3. Select **Raw text**
4. Paste the JSON above
5. Click **Import**

#### **Step 3: Set Environment Variable**

1. Click **Environments** (left panel)
2. Create new: `Resume Engine Local`
3. Add variable:
   - Key: `base_url`
   - Value: `http://localhost:8000`
4. Select this environment before testing

#### **Step 4: Run Test**

1. Click **1. Health Check**
2. Click **Send**
3. Should see: `"status": "healthy"`



## **PHASE 5 LAUNCH COMMANDS**

```bash
# 1. Navigate to project root
cd intelligent-resume-screening-engine

# 2. Build Docker images
docker-compose build

# 3. Start all services
docker-compose up

# 4. In another terminal, import Postman collection
# - Open Postman
# - File → Import → Raw text
# - Paste content of Resume_Engine_API.postman_collection.json
# - Click Import

# 5. Test Health Check
curl http://localhost:8000/api/v1/health

# 6. Access UI
# Open browser: http://localhost:8501

# 7. Access API Docs
# Open browser: http://localhost:8000/docs
```

---

## **What Happens at Each Step**

1. **docker-compose build** → Creates 2 Docker images (API + UI)
2. **docker-compose up** → Starts both containers, creates network
3. **Health check runs** → API responds before UI starts (dependency)
4. **Volumes mount** → `/ml_data/feedback` persists across restarts
5. **Both services ready** → API at 8000, UI at 8501
