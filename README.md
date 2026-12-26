# RAG PDF Assistant (Chat with PDF)

An end-to-end **Retrieval-Augmented Generation (RAG)** web application that allows users to upload any PDF document and ask questions answered strictly from its content—minimizing hallucinations and displaying the retrieved source chunks for transparency.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://rag-pdf-assistant-m4tde3pyww5q38jrxatesg.streamlit.app/)

👉 Live Demo
**[Try the RAG PDF Assistant App](https://rag-pdf-assistant-m4tde3pyww5q38jrxatesg.streamlit.app/)**

## Features
- **Instant PDF Indexing:** Extracts text from uploaded PDFs using `pypdf` and splits it into overlapping semantic chunks (`RecursiveCharacterTextSplitter`).
- **Semantic Vector Search:** Generates dense embeddings using `all-MiniLM-L6-v2` and stores them locally in a **FAISS** vector database for fast similarity search.
- **Grounded AI Responses:** Passes only the top-4 retrieved chunks to **Google Gemini (`gemini-3.5-flash-lite`)** with a strict prompt instructing the model to answer only from the provided context.
- **Transparency & Debugging:** Expandable section under each answer showing the exact retrieved text chunks used to generate the response.
- **Chat Interface:** Maintains conversation history for natural follow-up questions.

## Tech Stack
- **Frontend & Deployment:** Streamlit, Streamlit Cloud
- **Document Processing:** `pypdf`, `langchain-text-splitters`
- **Embeddings:** `sentence-transformers` (`all-MiniLM-L6-v2`)
- **Vector Store:** FAISS (`faiss-cpu`)
- **LLM:** Google Gemini API (`google-genai`, `gemini-3.5-flash-lite`)

## How It Works (RAG Pipeline)
1. **Extract & Chunk:** PDF text is extracted and divided into chunks (`chunk_size=800`, `chunk_overlap=150`).
2. **Embed & Store:** Each chunk is converted into a vector embedding and indexed in FAISS.
3. **Retrieve:** The user's question is embedded to retrieve the top 4 most relevant chunks via similarity search.
4. **Generate:** The retrieved chunks and question are sent to Gemini to generate an accurate, context-grounded answer.

## Run Locally

1. **Clone the repository:**
   `git clone https://github.com/Puneet-2220/RAG-PDF-Assistant.git`
   `cd RAG-PDF-Assistant`

2. **Install dependencies:**
   `pip install -r requirements.txt`

3. **Set your Gemini API Key:**
   Create `.streamlit/secrets.toml` in the project root:
   `GEMINI_API_KEY = "your_gemini_api_key_here"`

4. **Run the app:**
   `streamlit run app.py`

## Author
**Puneet Sharma**  
BTech (Artificial Intelligence & Data Science) — Engineering College Bharatpur  
- [GitHub](https://github.com/Puneet-2220)
- [LinkedIn](https://www.linkedin.com/in/mr-puneet-51a6bb220/)
