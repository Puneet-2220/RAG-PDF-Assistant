# RAG PDF Assistant

Streamlit app for querying uploaded PDFs using Retrieval-Augmented Generation (RAG). Extracts text, indexes chunks in FAISS with sentence-transformers embeddings, and sends the top retrieved chunks to Gemini (`gemini-3.5-flash-lite`) so answers stay grounded in the document.

- [Live Demo](https://rag-pdf-assistant-m4tde3pyww5q38jrxatesg.streamlit.app/)

## Setup
```bash
git clone https://github.com/Puneet-2220/RAG-PDF-Assistant.git
cd RAG-PDF-Assistant
pip install -r requirements.txt
streamlit run app.py
```

## Notes
- Pipeline: extracts PDF text with `pypdf`, splits it using `RecursiveCharacterTextSplitter` (`chunk_size=800`, `chunk_overlap=150`), embeds chunks with `all-MiniLM-L6-v2`, indexes them locally in FAISS (`faiss-cpu`), and retrieves the top 4 chunks per query.
- App flow: answers strictly from the retrieved context via `gemini-3.5-flash-lite`, maintains chat history for follow-ups, and shows the exact source chunks in an expandable section under each reply.
- Stack: Python, Streamlit, `pypdf`, `langchain-text-splitters`, `sentence-transformers`, `faiss-cpu`, `google-genai`.
- Scanned or image-only PDFs won't index properly because `pypdf` only reads embedded text (no OCR).
  
## Author
**Puneet**  
- GitHub: [Puneet-2220](https://github.com/Puneet-2220)
- LinkedIn: [Mr-Puneet](https://www.linkedin.com/in/mr-puneet-51a6bb220/)
- Hugging Face: [TechPuneet2220](https://huggingface.co/TechPuneet2220)
