import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="PDF RAG Chatbot")

st.title("📄 PDF RAG Chatbot")

# Upload PDF
st.header("Upload PDF")
pdf_file = st.file_uploader("Choose a PDF", type=["pdf"])

if pdf_file:
    files = {"file": (pdf_file.name, pdf_file, "application/pdf")}
    response = requests.post(f"{API_URL}/upload_pdf", files=files)

    if response.status_code == 200:
        st.success("PDF uploaded successfully!")

# Ask question
st.header("Ask Question")
question = st.text_input("Enter your question")

if st.button("Ask"):
    if question:
        response = requests.post(
            f"{API_URL}/ask",
            params={"question": question}
        )

        if response.status_code == 200:
            st.subheader("Answer")
            st.write(response.json()["answer"])
    else:
        st.warning("Please enter a question")
