# src/loader.py
from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path: str):
    """
    Load a PDF file and return documents as a list of Document objects.
    Each Document usually corresponds to one page of the PDF.
    """
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents
