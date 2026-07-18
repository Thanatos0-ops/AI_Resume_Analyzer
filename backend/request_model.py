from pydantic import BaseModel, Field


class MatchRequest(BaseModel):

    job_description: str = Field(description="Paste the job description")

