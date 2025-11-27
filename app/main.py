from fastapi import FastAPI, UploadFile, File, HTTPException
from typing import List
from app.file_handler import save_uploaded_pdfs
from app.pdf_utils import process_chunks_for_all_pdfs

app=FastAPI()

@app.post("/upload_pdfs/")
def upload_pdfs(files: List[UploadFile] = File(...)):
    # Accept multiple PDF files and save them to the uploads folder
    try:
        saved_files = save_uploaded_pdfs(files)
        return {"status": "success", "uploaded_files": saved_files}
    except Exception as e:
        raise HTTPException(status_code= 500, detail=str(e))
    
@app.post("/create_chunks/")
def create_chunks():
    """
    For each uploaded PDF, generating chunks using:
    - by_page
    - fixed_length
    - semantic_chunking (paragraph-based)
    Returns all chunks grouped by file and technique.
    """
    try: 
        chunked_data = process_chunks_for_all_pdfs()
        return chunked_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    