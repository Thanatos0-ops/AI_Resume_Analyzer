from pathlib import Path
from backend.resume import save_path
from backend.config import UPLOAD_DIR
from backend.llm import get_llm
from backend.ingestion import load_document, clean_document, split_document_chunking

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

def analyze(file_path: str):

    parser = JsonOutputParser()

    model = get_llm()

    resume_text = prepare_resume(file_path)

    prompt = PromptTemplate(
        template= """
You are an AI resume analyzer. Analyze the resume provided below and return the result as valid JSON only.

Do not include any explanations, markdown, or extra text.
Do not make up information. If something is missing, use an empty string or empty array.

Extract:
- Candidate information
- Education
- Work experience
- Projects
- Technical skills
- Certifications
- Strengths
- Weaknesses
- Overall resume feedback

Use this JSON format:

{{
  "name": "",
  "contact": {{
    "email": "",
    "phone": "",
    "location": ""
  }},
  "education": [],
  "experience": [],
  "projects": [],
  "skills": [],
  "certifications": [],
  "strengths": [],
  "weaknesses": [],
  "feedback": ""
}}

Resume:
{resume_text}

Format Instruction:
{format_instruction}
""",
    input_variables=['resume_text'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
    )

    chain = prompt | model | parser

    return chain.invoke({"resume_text" : resume_text})


if __name__ == "__main__":

    result =  analyze()
    print(result)

