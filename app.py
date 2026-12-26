import streamlit as st
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from google import genai

st.set_page_config(page_title="RAG PDF Assistant", page_icon="📄", layout="centered")
st.title("📄 Chat with PDF (RAG Assistant)")
st.caption("Upload any PDF and ask questions answered strictly from its content using FAISS + Gemini.")

# Use Streamlit Secrets if configured, otherwise ask in sidebar
api_key = st.secrets.get("GEMINI_API_KEY") if "GEMINI_API_KEY" in st.secrets else None
if not api_key:
    api_key = st.sidebar.text_input("Gemini API Key", type="password")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

@st.cache_resource
def load_embeddings():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def build_vector_store(pdf_file):
    reader = PdfReader(pdf_file)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    if not text.strip():
        return None, 0
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150)
    chunks = splitter.split_text(text)
    embeddings = load_embeddings()
    return FAISS.from_texts(chunks, embedding=embeddings), len(chunks)

if uploaded_file:
    if st.session_state.get("pdf_name") != uploaded_file.name:
        with st.spinner("Reading PDF and building FAISS index..."):
            vs, n_chunks = build_vector_store(uploaded_file)
            st.session_state.vector_store = vs
            st.session_state.n_chunks = n_chunks
            st.session_state.pdf_name = uploaded_file.name
            st.session_state.messages = []

    if st.session_state.vector_store is None:
        st.error("Could not extract text from this PDF (it might be a scanned image).")
    else:
        st.success(f"Ready: **{uploaded_file.name}** ({st.session_state.n_chunks} chunks indexed)")

        # Display chat history
        for msg in st.session_state.get("messages", []):
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        question = st.chat_input("Ask a question from the PDF...")
        if question:
            if not api_key:
                st.warning("Please enter your Gemini API Key in the sidebar.")
            else:
                st.session_state.messages.append({"role": "user", "content": question})
                with st.chat_message("user"):
                    st.write(question)

                docs = st.session_state.vector_store.similarity_search(question, k=4)
                context = "\n\n".join(d.page_content for d in docs)

                prompt = (
                    "Answer the question ONLY using the context below. "
                    "If the answer is not in the context, say 'I could not find this in the PDF.'\n\n"
                    f"Context:\n{context}\n\nQuestion: {question}"
                )

                client = genai.Client(api_key=api_key)
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=prompt,
                        )
                        answer = response.text
                        st.write(answer)
                    with st.expander("View Retrieved Context Chunks"):
                        for i, d in enumerate(docs, 1):
                            st.markdown(f"**Chunk {i}:**\n{d.page_content}")

                st.session_state.messages.append({"role": "assistant", "content": answer})
