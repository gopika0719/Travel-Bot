from fastapi import APIRouter, UploadFile, File, HTTPException
from pydantic import BaseModel
from backend.services.ingestion import process_uploaded_file
from backend.services.vector_db import add_documents_to_db
from backend.services.llm_pipeline import get_qa_chain

router = APIRouter()

class QueryRequest(BaseModel):
    query: str

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        chunks = process_uploaded_file(file)
        add_documents_to_db(chunks)
        return {"message": f"Successfully ingested {file.filename} into {len(chunks)} chunks."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/query")
async def query_bot(request: QueryRequest):
    try:
        rag_chain, retriever = get_qa_chain()

        # Get the answer
        answer = rag_chain.invoke(request.query)

        # Get source documents separately for attribution
        source_docs = retriever.invoke(request.query)
        sources = list(set(doc.metadata.get("document_name", "Unknown") for doc in source_docs))

        return {
            "answer": answer,
            "sources": sources
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
