from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from backend.core.config import settings

def get_embeddings_model():
    return HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)

def get_vector_store():
    embeddings = get_embeddings_model()
    return Chroma(
        persist_directory=settings.CHROMA_PERSIST_DIR,
        embedding_function=embeddings
    )

def add_documents_to_db(chunks):
    vector_store = get_vector_store()
    vector_store.add_documents(documents=chunks)
    vector_store.persist()
