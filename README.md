# 📄 SmartDoc AI (OCR + RAG + LLM)

## 📌 Overview
SmartDoc AI เป็นระบบวิเคราะห์เอกสารสัญญาก่อสร้าง โดยใช้เทคโนโลยี OCR, RAG และ LLM เพื่อช่วยให้ผู้ใช้สามารถถาม-ตอบข้อมูลจากเอกสารได้อย่างรวดเร็ว

---

## 🚀 Features
- รองรับการอัปโหลดเอกสาร PDF หลายไฟล์ (Multi-document)
- ค้นหาข้อมูลจากเอกสารด้วย RAG
- แสดงคำตอบพร้อมแหล่งอ้างอิง
- ใช้ LLM (LLaMA3 ผ่าน Ollama) แบบ Local (ไม่ต้องใช้ API)

---

## 🧠 Technologies Used
- **OCR / PDF Processing**: PyMuPDF
- **Embedding Model**: SentenceTransformer (all-MiniLM-L6-v2)
- **Vector Database**: FAISS
- **LLM**: Ollama (LLaMA3)
- **Frontend**: Streamlit

---

## ⚙️ Installation

### 1. Clone Repository
```bash
git clone <your-repo-url>
cd smartdoc