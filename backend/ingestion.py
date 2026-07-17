from pathlib import Path
from backend.config import UPLOAD_DIR

from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter



def load_document(file_path: str) -> list:

    suffix = Path(file_path).suffix.lower()

    if suffix == ".pdf":
        return PyPDFLoader(str(file_path)).load()
    
    if suffix == ".docx":
        return Docx2txtLoader(str(file_path)).load()
    
    raise ValueError("Only .pdf and .docx files are supported")





def clean_document(documents: list) -> str:

    if not documents:
        raise ValueError("No content extracted from document")

    document = "\n\n".join(doc.page_content for doc in documents)
    
    return document




def split_document_chunking(document: str) -> list:

    text_splitter = RecursiveCharacterTextSplitter(chunk_size= 2000, chunk_overlap = 400)

    return text_splitter.split_text(document)





if __name__ == "__main__":

    documents = load_document(str(UPLOAD_DIR / "Resume.pdf"))

    cleaned_docs = clean_document(documents)

    print(split_document_chunking(cleaned_docs))
