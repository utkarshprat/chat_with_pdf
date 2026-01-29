# 📄 Chat with PDFs using Ollama (Mistral)

---

## Project Title
**Chat with PDFs – RAG-based AI Assistant (Ollama + Mistral)**

---

## Project Overview
This project is a **Retrieval-Augmented Generation (RAG)** based AI application that allows users to upload PDF documents and ask questions about their content.  
The system answers queries **strictly based on the uploaded PDF**, preventing hallucinations by grounding responses in retrieved document context.

The project is built using **open-source models only**, leveraging **Ollama with the Mistral LLM**, and is designed to meet **AI Prototyping Engineer assessment requirements**.

---

## Key Features
- Upload and query PDF documents
- Context-grounded answers (no hallucinations)
- Open-source LLM (Mistral via Ollama)
- Semantic search using vector embeddings
- Simple and interactive Streamlit UI
- Modular and extensible codebase

---

## System Architecture

```
PDF Upload
   ↓
Text Extraction
   ↓
Chunking with Overlap
   ↓
Embeddings (Ollama)
   ↓
FAISS Vector Store
   ↓
Retriever
   ↓
Mistral LLM (Ollama)
   ↓
Final Answer
```

---

## Technologies Used

- **Programming Language:** Python
- **LLM:** Mistral (via Ollama)
- **Embeddings:** nomic-embed-text (Ollama)
- **Vector Database:** FAISS
- **Framework:** LangChain (latest modular APIs)
- **UI:** Streamlit
- **PDF Processing:** PyPDF

---

## Project Structure

```
chat_with_pdf/
│── app.py          # Streamlit UI
│── ingest.py       # PDF ingestion & chunking
│── rag.py          # RAG pipeline
│── requirements.txt
```

---

## How the System Works

1. User uploads a PDF file.
2. The PDF text is extracted and split into chunks with overlap.
3. Each chunk is converted into vector embeddings using Ollama.
4. Embeddings are stored in a FAISS vector database.
5. When a user asks a question, relevant chunks are retrieved.
6. The retrieved context is passed to the Mistral LLM.
7. The LLM generates an answer strictly from the provided context.

---

## Hallucination and Quality Control

### Causes of Hallucination
- Insufficient or missing document context
- LLM answering beyond retrieved data

### Guardrails Implemented
- **Context-only prompt enforcement**
- **Explicit refusal logic** when answer is not found
- **Temperature set to zero** for deterministic outputs

**Fallback Response:**
```
Answer not found in the document.
```

---

## Advanced Capability Implemented in the Project

### Cost Optimization & Local Inference
- Uses **local Ollama models** instead of paid APIs
- Eliminates token-based billing
- Improves data privacy for enterprise use

**Trade-offs:**
- Requires local system resources
- Slightly lower accuracy than large proprietary models

---

## How to Run the Program (Step-by-Step)

### 1️⃣ Create and Activate Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 3️⃣ Pull Required Ollama Models
```bash
ollama pull mistral
ollama pull nomic-embed-text
```

Ensure Ollama is running:
```bash
ollama run mistral
```

### 4️⃣ Run the Application
```bash
streamlit run app.py
```

Open in browser:
```
http://localhost:8501
```

---

## Example Output

**User Question:**
```
What is the main objective of the document?
```

**AI Response:**
```
The main objective of the document is to describe...
```

If the answer is not present:
```
Answer not found in the document.
```

---

## Future Improvements

- Multi-PDF querying
- Source citations with page numbers
- Conversation memory
- FastAPI backend
- Authentication & role-based access
- Feedback-based response improvement

---

## Conclusion
This project demonstrates a complete **RAG-based AI system** using open-source tools.  
It effectively mitigates hallucinations, supports document-grounded reasoning, and is suitable for enterprise and assessment use cases.

---

## Author Name
**Utkarsh Pratap**

---

## Project Type
**AI / LLM / RAG Prototype (Assessment Project)**  
