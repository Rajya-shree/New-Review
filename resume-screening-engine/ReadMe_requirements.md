# Resume Screening Engine - Python Dependencies
# Cross-platform compatible package list
# 
# Platform notes:
# - Most packages are pure Python (work everywhere)
# - PyTorch/Torch: Auto-selects CPU version for cross-platform compatibility
# - Spacy: Handles architecture-specific wheels automatically
# - Streamlit: Works on all platforms
#
# If you experience installation issues on your specific platform,
# see the troubleshooting section below

# ============================================================================
# Core Framework
# ============================================================================
fastapi              # REST API framework
uvicorn>=0.24.0      # ASGI server (production-ready)

# ============================================================================
# Resume Processing & Parsing
# ============================================================================
spacy==3.7.2                                          # NLP library (handles ARM64/x86_64 automatically)
pdfplumber==0.10.3                                    # PDF extraction
docx2txt==0.8                                         # DOCX extraction
# Spacy language model - downloads automatically on first use
# To pre-download: python -m spacy download en_core_web_md
en-core-web-md @ https://github.com/explosion/spacy-models/releases/download/en_core_web_md-3.7.0/en_core_web_md-3.7.0-py3-none-any.whl

# ============================================================================
# Utilities & Web Framework
# ============================================================================
python-multipart      # Form data parsing for FastAPI
pydantic>=2.0         # Data validation
pydantic-settings>=2.0 # Configuration management
requests>=2.31.0      # HTTP client library

# ============================================================================
# Machine Learning & NLP (Phase 3+)
# ============================================================================
# Sentence transformers for semantic matching
sentence-transformers==2.6.1

# PyTorch - core ML library
# CPU version works on all platforms (slightly slower than GPU but universal)
# For GPU support: Edit this file based on your GPU type
# - NVIDIA GPU: torch>=2.1.0 (default, works with CUDA)
# - Apple Silicon GPU: torch>=2.1.0 (uses MPS acceleration natively)
# - CPU Only: torch>=2.1.0 (works everywhere, used here)
torch>=2.1.0

# Numerical computing library
numpy>=1.24.0

# Transformers for advanced NLP
transformers>=4.32.0  # Hugging Face transformers

# Scientific computing
scipy>=1.10.0         # Scientific computing
scikit-learn>=1.3.0   # Machine learning algorithms

# ============================================================================
# Frontend (Streamlit)
# ============================================================================
streamlit>=1.50.0     # Interactive web UI (works on all platforms)

# ============================================================================
# Optional: Platform-Specific GPU Support
# ============================================================================
# 
# FOR NVIDIA GPU ACCELERATION (Linux/Windows with NVIDIA cards):
# Replace torch>=2.1.0 with:
#   torch>=2.1.0 --index-url https://download.pytorch.org/whl/cu121
# 
# FOR APPLE SILICON GPU ACCELERATION (macOS with M1/M2/M3):
# No changes needed - torch will auto-detect Metal Performance Shaders (MPS)
# If experiencing issues, set env var: PYTORCH_ENABLE_MPS_FALLBACK=1
# 
# FOR WINDOWS WSL2 WITH GPU:
# Install NVIDIA CUDA toolkit in WSL2, then use NVIDIA GPU index URL
#
# FOR CPU-ONLY (No GPU):
# Current configuration uses CPU by default (suitable for testing)
# For production, consider GPU acceleration based on platform

# ============================================================================
# Development & Testing (Optional - uncomment for development)
# ============================================================================
# pytest>=7.4.0         # Testing framework
# pytest-asyncio>=0.21.0 # Async test support
# black>=23.0.0         # Code formatter
# flake8>=6.0.0         # Linting
# mypy>=1.4.0           # Type checking