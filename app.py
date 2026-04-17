import streamlit as st
import fitz 
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests

#MODEL
model = SentenceTransformer('all-MiniLM-L6-v2')

#PDF → TEXT
def extract_text(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text

#CHUNK
def chunk(text, size=300):
    return [text[i:i+size] for i in range(0, len(text), size)]

#BUILD INDEX
def build(chunks):
    vectors = model.encode(chunks)
    index = faiss.IndexFlatL2(len(vectors[0]))
    index.add(np.array(vectors))
    return index

#SEARCH
def search(query, chunks, index):
    q_vec = model.encode([query])
    D, I = index.search(np.array(q_vec), k=3)
    return [chunks[i] for i in I[0]]

#LLM (Ollama)
def ask(context, query):
    prompt = f"""
คุณเป็นผู้ช่วยวิเคราะห์สัญญาก่อสร้าง

ข้อมูล:
{context}

คำถาม:
{query}

ให้ตอบเป็นภาษาไทยแบบสั้น กระชับ และอ้างอิงข้อในสัญญา
ถ้าไม่มีข้อมูลให้ตอบว่า "ไม่พบข้อมูลในเอกสาร"
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]

#UI
st.title("📄 SmartDoc AI")

files = st.file_uploader("Upload Contract PDFs", accept_multiple_files=True)

if files:
    all_chunks = []

    for file in files:
        text = extract_text(file)
        chunks = chunk(text)

        chunks = [f"[{file.name}] {c}" for c in chunks]

        all_chunks.extend(chunks)

    index = build(all_chunks)

    st.success("All Documents Ready!")

    q = st.text_input("Ask a question")

    if q:
        results = search(q, all_chunks, index)
        context = "\n".join(results)

        answer = ask(context, q)

        st.subheader("Answer")
        st.write(answer)

        st.subheader("Sources (อ้างอิง)")
        st.write(results)