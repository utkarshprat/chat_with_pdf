import streamlit as st
import os

from ingest import ingest_pdf
from rag import build_rag

st.set_page_config(page_title="Chat with PDFs")
st.title("📄 Chat with PDFs (Ollama Only)")

# Initialize session state
if "qa_chain" not in st.session_state:
    st.session_state.qa_chain = None

uploaded_file = st.file_uploader("Upload a PDF", type=["pdf"])

if uploaded_file and st.session_state.qa_chain is None:
    os.makedirs("data", exist_ok=True)

    pdf_path = "data/temp.pdf"
    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    with st.spinner("Processing PDF..."):
        chunks = ingest_pdf(pdf_path)
        st.session_state.qa_chain = build_rag(chunks)

    st.success("PDF processed. You can now ask questions.")

# Ask question
if st.session_state.qa_chain is not None:
    question = st.text_input("Ask a question about the PDF")

    if st.button("Ask"):
        with st.spinner("Thinking..."):
            answer = st.session_state.qa_chain(question)
            st.write(answer)
