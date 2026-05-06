from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_openai import ChatOpenAI
from backend.services.vector_db import get_vector_store
from backend.core.config import settings

def get_llm():
    """Returns an LLM instance routed through OpenRouter (free tier)."""
    return ChatOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=settings.OPENROUTER_API_KEY,
        model="openrouter/free",
        temperature=0,
        default_headers={
            "HTTP-Referer": "http://localhost",
            "X-Title": "Travel Reimbursement Assistant"
        }
    )

def format_docs(docs):
    """Format retrieved documents into a single context string."""
    return "\n\n".join(doc.page_content for doc in docs)

def get_qa_chain():
    vector_store = get_vector_store()
    retriever = vector_store.as_retriever(search_kwargs={"k": 4})

    prompt_template = """You are an HR Travel Policy Assistant.
Answer the question ONLY using the provided context.
If the answer is not in the context, say exactly: "Policy information not found."

Context: {context}

Question: {question}

Output your answer clearly, using bullet points if appropriate.
Answer:"""

    PROMPT = PromptTemplate(
        template=prompt_template, input_variables=["context", "question"]
    )

    rag_chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | PROMPT
        | get_llm()
        | StrOutputParser()
    )
    return rag_chain, retriever
