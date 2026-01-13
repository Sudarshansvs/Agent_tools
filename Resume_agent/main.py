from fastapi import FastAPI
from uuid import uuid4
from resume_logic import analyze_jd, rewrite_resume, calculate_match_score

from models import ResumeRequest, ResumeResponse, ResumeRecord
from storage import (
    memory_store,
    init_csv,
    save_to_csv,
    read_all_from_csv
)
from resume_logic import process_resume

# from resume_logic import analyze_and_optimize_resume

app = FastAPI(title="Resume Optimization Agent")
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# from fastapi.staticfiles import StaticFiles

# app.mount("/", StaticFiles(directory="ui", html=True), name="ui")


@app.on_event("startup")
def startup():
    init_csv()

@app.post("/optimize-resume")
def optimize_resume(payload: ResumeRequest):
    resume_id = str(uuid4())

    jd_analysis = analyze_jd(payload.job_description)

    record = ResumeRecord(
        resume_id=resume_id,
        user_id=payload.user_id,
        job_description=payload.job_description,
        original_resume=payload.resume_text,
        jd_analysis=jd_analysis,
        status="PENDING_APPROVAL"
    )

    memory_store[resume_id] = record

    return {
        "resume_id": resume_id,
        "status": "PENDING_APPROVAL",
        "jd_analysis": jd_analysis
    }

from typing import Dict

@app.post("/approve/{resume_id}")
def approve_resume(resume_id: str, edited_jd_analysis: Dict = None):
    if resume_id not in memory_store:
        return {"error": "Invalid resume_id"}

    record = memory_store[resume_id]

    if record.status != "PENDING_APPROVAL":
        return {"error": f"Invalid status: {record.status}"}

    # Allow human edits
    if edited_jd_analysis:
        record.jd_analysis = edited_jd_analysis

    # Rewrite resume
    optimized_resume = rewrite_resume(
        record.original_resume,
        record.jd_analysis
    )

    score = calculate_match_score(record.jd_analysis, optimized_resume)

    record.optimized_resume = optimized_resume
    record.match_score = score
    record.status = "COMPLETED"

    save_to_csv(record)

    return {
        "resume_id": resume_id,
        "status": "COMPLETED",
        "optimized_resume": optimized_resume,
        "match_score": score
    }


@app.get("/resumes")
def get_all_resumes():
    return read_all_from_csv()

