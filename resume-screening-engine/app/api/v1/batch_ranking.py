"""
Batch Resume Ranking Endpoint

Processes multiple resumes against a single job description
and returns ranked candidates with detailed analysis.

API: POST /api/v1/parse/resumes
"""

from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import List, Optional
import logging
import tempfile
import shutil
import os

from app.services.parser.spacy_parser import SpacyResumeParser
from app.services.feature_engine import extract_resume_features, extract_jd_features
from app.services.ranking import RankingEngine

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/parse/resumes")
async def parse_multiple_resumes(
    files: List[UploadFile] = File(...),
    job_description: str = Form(...),
    role: Optional[str] = Form(default=None),
    min_experience: Optional[float] = Form(default=2.0)
):
    """
    Process multiple resumes and rank against job description.
    
    Args:
        files: List of resume files (PDF or DOCX)
        job_description: Job description text
        role: Target role (optional)
        min_experience: Minimum required experience in years
    
    Returns:
        {
            "success": bool,
            "ranking_result": List of ranked candidates,
            "metadata": Analysis metadata,
            "parse_errors": Any parsing errors
        }
    """
    if not files:
        raise HTTPException(
            status_code=400,
            detail="No resume files provided"
        )
    
    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description required"
        )
    
    resumes = []
    parse_errors = []
    temp_files = []
    
    try:
        # Parse all resumes
        for idx, file in enumerate(files):
            temp_path = None
            try:
                logger.info(f"Parsing resume {idx + 1}/{len(files)}: {file.filename}")
                
                # Save uploaded file to temp location
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    content = await file.read()
                    tmp.write(content)
                    temp_path = tmp.name
                    temp_files.append(temp_path)
                
                # Parse with SpacyResumeParser
                parser = SpacyResumeParser(file_path=temp_path)
                parsed = parser.parse("")
                
                # Extract features
                features = extract_resume_features(parsed)
                resumes.append(features)
                
            except Exception as e:
                logger.error(f"Failed to parse {file.filename}: {str(e)}")
                parse_errors.append({
                    "filename": file.filename,
                    "error": str(e)
                })
        
        if not resumes:
            raise HTTPException(
                status_code=400,
                detail=f"Failed to parse all resumes. Errors: {parse_errors}"
            )
        
        # Extract JD features
        jd_features = extract_jd_features(job_description)
        jd_features["min_experience"] = float(min_experience)
        jd_features["role"] = role or "Custom"
        
        # Rank all resumes
        ranking_engine = RankingEngine()
        ranking_result = ranking_engine.rank_resumes(resumes, jd_features)
        
        return {
            "success": True,
            "ranking_result": ranking_result["results"],
            "metadata": ranking_result["metadata"],
            "parse_errors": parse_errors if parse_errors else None
        }
    
    finally:
        # Cleanup temp files
        for temp_path in temp_files:
            try:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
            except Exception as e:
                logger.warning(f"Failed to cleanup temp file {temp_path}: {e}")
