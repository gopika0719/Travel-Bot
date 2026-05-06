# PROJECT CONTEXT — WEEK 1
## Project Name:
Travel Reimbursement Assistant (PRJ-143)

## Objective:
Build a GenAI-powered assistant that helps employees understand travel reimbursement policies, required documents, and eligibility using a document-grounded Q&A system (RAG-based).

---

## WEEK 1 GOAL:
Establish a **working foundation**:
1. Knowledge base creation
2. Document ingestion + parsing
3. Vector storage (embeddings)
4. Basic chatbot (retrieval + answer)

---

## CORE FUNCTIONALITY (WEEK 1):
- Upload policy documents (PDF / DOCX)
- Extract and clean text
- Chunk text into semantic sections
- Generate embeddings
- Store in vector database
- Accept user query
- Retrieve relevant chunks
- Generate answer using LLM

---

## ARCHITECTURE:

User (Streamlit UI)
        ↓
FastAPI Backend
        ↓
Retriever (Chroma DB)
        ↓
LLM (via API / OpenRouter / Gemini / etc.)
        ↓
Response with context

---

## TECH STACK:

### Backend:
- FastAPI

### Frontend:
- Streamlit

### LLM Orchestration:
- LangChain (v1 preferred)

### Vector DB:
- Chroma (persistent storage)

### Embeddings:
- sentence-transformers/all-MiniLM-L6-v2 (local)

### LLM Options:
- OpenRouter (free models)
- Gemini (free tier)
- OpenAI (optional if available)

---

## DATA FLOW:

1. Document Upload
2. Text Extraction
3. Chunking:
   - Chunk size: 500–800 tokens
   - Overlap: 100 tokens

4. Metadata:
   - document_name
   - section
   - page_number

5. Embedding Generation
6. Store in Chroma DB

7. Query Flow:
   - User query
   - Convert to embedding
   - Retrieve top-k chunks (k=3–5)
   - Pass context to LLM
   - Generate structured answer

---

## PROMPT STRUCTURE (INFERENCE):

System Instruction:
- You are an HR Travel Policy Assistant.
- Answer ONLY using provided context.
- If not found, say: "Policy information not found."

Input:
- User Query
- Retrieved Context

Output Format:
- Direct Answer
- Bullet Points
- Source reference (if available)

---

## WEEK 1 DELIVERABLES:

### Features:
✔ Document upload  
✔ Chunking + embeddings  
✔ Vector DB setup  
✔ Basic chatbot  
✔ Retrieval working  

### Testing:
✔ Test with 5–10 sample queries  
✔ Validate retrieval relevance  
✔ Ensure no hallucination  

---

## TEST CASES:

1. "Is hotel reimbursement allowed?"
2. "What documents are needed for flight claims?"
3. "Can I claim food expenses?"
4. "What is the approval process?"

Expected:
- Answers must come from document
- No fabricated info

---

## LIMITATIONS (WEEK 1):
- No memory
- No user login
- No feedback loop
- No multi-doc reasoning

---

## SUCCESS CRITERIA:
- Accurate retrieval
- Relevant answers
- No hallucination
- Clean working UI + API

---

## FUTURE (WEEK 2+):
- Citations
- Feedback system
- Admin panel
- Smart checklist generation