import os
import tempfile
from fastapi import UploadFile
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def process_uploaded_file(file: UploadFile):
    # Save file temporarily
    suffix = os.path.splitext(file.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
        temp_file.write(file.file.read())
        temp_path = temp_file.name

    # Load document
    if suffix.lower() == ".pdf":
        loader = PyPDFLoader(temp_path)
    elif suffix.lower() in [".doc", ".docx"]:
        loader = Docx2txtLoader(temp_path)
    else:
        os.remove(temp_path)
        raise ValueError("Unsupported file format")
    
    documents = loader.load()
    
    # Clean up temp file
    os.remove(temp_path)

    # Chunking
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = text_splitter.split_documents(documents)
    
    # Add metadata
    for chunk in chunks:
        chunk.metadata["document_name"] = file.filename
        
    return chunks
