# RAG PDF Assistant (Chat with PDF)

An end-to-end **Retrieval-Augmented Generation (RAG)** web app that lets users upload any PDF and ask questions answered strictly from the document's content.

## Tech Stack
- **Frontend:** Streamlit
- **PDF Parsing & Chunking:** `pypdf`, `langchain-text-splitters`
- **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)
- **Vector Store:** FAISS (`faiss-cpu`)
- **LLM:** Google Gemini API (`gemini-3.5-flash-lite`)

## Author
- **Puneet Sharma** — BTech (AI & Data Science), Engineering College Bharatpur
