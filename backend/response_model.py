from pydantic import BaseModel, Field


class JobMatchResult(BaseModel):

    matched_skills: list[str] = Field(description="Skills present in both the resume and the job description")
    
    missing_skills: list[str] = Field(description="Skills requested in the job description but missing from the resume")
    
    ats_score: int = Field(description="Estimated ATS compatibility score from 0 to 100")
    
    match_score: int = Field(description="Overall job match compatibility score from 0 to 100")
    
    strengths: list[str] = Field(description="List of candidate's strengths relative to the job requirements")
    
    weaknesses: list[str] = Field(description="List of candidate's weaknesses/gaps relative to the job requirements")
    
    feedback: str = Field(description="Detailed constructive feedback on how to improve the resume for this job")