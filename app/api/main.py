from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from typing import Optional
import shutil
import os
from pathlib import Path

from ..analysis_coordinator import AnalysisCoordinator
from ..api.schemas.analysis import AnalysisRequest, AnalysisResponse, HealthResponse

app = FastAPI(
    title="AI Writing Analyzer API",
    description="Privacy-first, offline-capable AI detection API.",
    version="1.0.0"
)

@app.get("/api/v1/health", response_model=HealthResponse)
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}

@app.post("/api/v1/analyze-text", response_model=AnalysisResponse)
async def analyze_text(request: AnalysisRequest):
    mode = "advanced" if request.advanced else "basic"
    coordinator = AnalysisCoordinator(mode=mode)
    
    try:
        data = coordinator.analyze_text(request.text)
        return {**data['results'], "contributors": data['contributors'], "mode": mode}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/analyze", response_model=AnalysisResponse)
async def analyze_file(
    file: UploadFile = File(...),
    advanced: bool = Form(False)
):
    mode = "advanced" if advanced else "basic"
    coordinator = AnalysisCoordinator(mode=mode)
    
    # Save temp file
    temp_dir = Path("temp_uploads")
    temp_dir.mkdir(exist_ok=True)
    temp_path = temp_dir / file.filename
    
    try:
        with temp_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        data = coordinator.analyze_file(temp_path)
        return {**data['results'], "contributors": data['contributors'], "mode": mode}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if temp_path.exists():
            os.remove(temp_path)
