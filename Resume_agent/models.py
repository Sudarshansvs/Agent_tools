from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class ResumeRequest(BaseModel):
    user_id: str
    job_description: str
    resume_text: str

class ResumeResponse(BaseModel):
    resume_id: str
    optimized_resume: str
    match_score: int

from pydantic import BaseModel
from typing import Optional, Dict

class ResumeRecord(BaseModel):
    resume_id: str
    user_id: str
    job_description: str
    original_resume: str

    jd_analysis: Dict
    optimized_resume: Optional[str] = None
    match_score: Optional[int] = None

    status: str  # "PENDING_APPROVAL", "APPROVED", "COMPLETED"
