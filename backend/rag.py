from pathlib import Path
from backend.llm import get_llm
from backend.ingestion import load_document, clean_document, split_document_chunking
from backend.response_model import JobMatchResult

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

def prepare_resume(file_path: str):

    documents = load_document(file_path)

    cleaned_text = clean_document(documents)

    if len(cleaned_text) <= 10000:
        
        return cleaned_text
    
    else:

        chunks = split_document_chunking(cleaned_text)
    
    return chunks

def analyze(file_path: str, job_description: str):

    parser = JsonOutputParser(pydantic_object=JobMatchResult)

    model = get_llm()

    resume_text = prepare_resume(file_path)

    prompt = PromptTemplate(
        template= """
    You are an expert AI recruiter and resume matcher. Compare the candidate's resume with the job description provided below.
Extract and evaluate the skills, ATS score, and general fit. Return your assessment in the requested JSON format only.
Job Description:
{job_description}

Resume:
{resume_text}

Format Instructions:
{format_instruction}
""",
    input_variables=['resume_text', 'job_description'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
    )

    chain = prompt | model | parser

    return chain.invoke({
        "resume_text" : resume_text,
        "job_description": job_description
        })

