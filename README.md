
# 📄 PDF Upload and Multi-Chunking API(reads only text only for now)

This project is a FastAPI + Streamlit-based application that allows you to:
- Upload multiple PDF files
- Extract text using various chunking techniques
- Save the extracted text in a structured JSON file

---

## 🚀 Features

- Upload and process multiple PDFs
- Supports multiple chunking techniques:
  - By Page
  - Fixed-Length
  - Semantic Chunking (paragraph based for now)
- Stores results in `chunks_output.json`
- Streamlit frontend with automatic chunking
- Swagger UI support for manual API testing

---

## 📁 Project Structure

```
chat_with_multiple_pdf/
├── app/
│   ├── main.py               # FastAPI app with API endpoints
│   ├── config.py             # Configuration for paths
│   ├── file_handler.py       # Handles saving uploaded files
│   ├── pdf_utils.py          # Contains chunking logic
│   └── data/
│       ├── uploads/          # Stores uploaded PDF files
│       └── chunks_output.json # Stores chunked text
├── app.py                    # Streamlit frontend
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone the Project

```
git clone <your-repo>
cd chat_with_multiple_pdf
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

> Note: Use Python version 3.10 or 3.11. Python 3.12+ is not supported by some dependencies.

---

## 🛠️ Running the App

### Start the FastAPI Backend

```
uvicorn app.main:app --reload
```

Access Swagger UI at:
```
http://localhost:8000/docs
```

### Start the Streamlit Frontend

```
streamlit run app/app.py
```

Upload PDFs and generate chunks directly from the interface.

---

## 🗂️ Output

The processed chunk data is saved in:

```
app/data/chunks_output.json
```

This file contains all chunks organized by:
- File name
- Chunking technique
- Chunk number and content

### 📄 Sample chunks_output.json Format

```json
{
  "example.pdf": {
    "chunks_by_technique": {
      "by_page": {
        "chunk_1": "Text from page 1",
        "chunk_2": "Text from page 2"
      },
      "fixed_length": {
        "chunk_1": "First 500 characters...",
        "chunk_2": "Next 500 characters..."
      },
      "semantic_chunking": {
        "chunk_1": "First paragraph with meaning...",
        "chunk_2": "Next paragraph..."
      }
    }
  }
}
```

---

## 🔧 Future Scope

- Add real semantic chunking using Groq or sentence embeddings
- Export chunked data to `.txt` or `.csv`
- Extract tables and images (currently not supported)
- Add search and filtering in frontend

---

## 📝 Notes

- Currently works with text-based PDFs only
- PDF files with images or scanned content will be ignored
- No image extraction or OCR support as of now
