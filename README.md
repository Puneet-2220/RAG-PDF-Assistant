# RAG PDF Assistant

Streamlit app for querying uploaded PDFs using Retrieval-Augmented Generation (RAG). Extracts text, indexes chunks in FAISS with sentence-transformers embeddings, and sends the top retrieved chunks to Gemini (`gemini-3.5-flash-lite`) so answers stay grounded in the document.

[Live Demo](https://rag-pdf-assistant-m4tde3pyww5q38jrxatesg.streamlit.app/)

## Setup

```bash
git clone [https://github.com/Puneet-2220/RAG-PDF-Assistant.git](https://github.com/Puneet-2220/RAG-PDF-Assistant.git)
cd RAG-PDF-Assistant
pip install -r requirements.txt
streamlit run app.py
```

## Author
**Puneet**  
- [GitHub](https://github.com/Puneet-2220)
- [Linkedin](https://www.linkedin.com/in/mr-puneet-51a6bb220/)
