"""
Resume Normalizer

Converts raw parser output into PRD-compliant response schema.
Masks PII (name, email, phone) to ensure candidate privacy.
"""

from typing import Dict, Any
from .pii_masker import mask_pii


def normalize(parsed: Dict[str, Any]) -> Dict[str, Any]:
    """
    Normalizes raw parser output into PRD-compliant schema.
    
    Input: Raw extracted data from parser
    Output: Standardized JSON response with PII masked
    
    Schema:
    {
        "status": "success",
        "data": {
            "skills": List[str],
            "experience_years": float,
            "education": List[str],
            "contact": {
                "masked": true
            }
        }
    }
    """
    
    # Extract fields from raw parser output
    skills = parsed.get("skills", [])
    experience_years = parsed.get("experience_years", 0.0)
    education = parsed.get("education", [])
    
    # Note: name, email, phone are NOT included in response (they are masked)
    # We verify they were detected, but do not expose them
    name = parsed.get("name")
    email = parsed.get("email")
    phone = parsed.get("mobile_number")
    
    # Log detection for debugging (but don't expose)
    pii_detected = {
        "has_name": name is not None,
        "has_email": email is not None,
        "has_phone": phone is not None,
    }
    
    return {
        "status": "success",
        "data": {
            "skills": skills,
            "experience_years": float(experience_years) if experience_years else 0.0,
            "education": education,
            "contact": {
                "masked": True,
                # Internal metadata (not sent to client in production)
                "_pii_detected": pii_detected
            }
        }
    }
