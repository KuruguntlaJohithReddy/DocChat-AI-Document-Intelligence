# DocChat — AI Document Intelligence

Chat with your PDF documents using AI. Upload any legal contract, HR policy, or product catalog and ask questions in plain English.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-green)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama3-orange)

## Features
- Upload PDF documents (legal, HR, product catalogs)
- Ask questions in natural language
- Answers retrieved directly from document — no hallucinations
- 3D animated UI with Three.js

## Tech Stack
- **Backend:** Python, Flask
- **LLM:** Groq API (Llama 3.1)
- **Vector DB:** ChromaDB
- **Embeddings:** Sentence Transformers (local)
- **PDF Parsing:** PyMuPDF
- **Frontend:** HTML, CSS, JavaScript, Three.js

## Setup
1. Clone the repo
2. Create virtual environment: `python -m venv venv`
3. Activate: `venv\Scripts\activate`
4. Install: `pip install -r requirements.txt`
5. Create `.env` and add: `GROQ_API_KEY=your_key_here`
6. Run: `python app.py`
7. Open `http://127.0.0.1:5000`