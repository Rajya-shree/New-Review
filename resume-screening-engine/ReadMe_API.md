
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

