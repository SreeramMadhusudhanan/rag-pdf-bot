from fastapi import FastAPI, UploadFile, File
import shutil
import os

from pdf_utils import read_pdf
from rag_utils import create_vector_store, retrieve_chunks
from llm import ask_llm

app = FastAPI()

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = read_pdf(file_path)
    create_vector_store(text)

    return {"message": "PDF uploaded and processed successfully"}


@app.post("/ask")
async def ask_question(question: str):
    chunks = retrieve_chunks(question)

    if not chunks:
        return {"answer": "I don't know"}

    context = "\n".join(chunks)
    answer = ask_llm(context, question)

    return {"answer": answer}
