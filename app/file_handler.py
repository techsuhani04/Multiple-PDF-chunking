import os
import shutil       # Provides high-level file operations (used here to save uploaded file)
from fastapi import UploadFile, HTTPException
from typing import List

UPLOAD_DIR = "app/data/uploads"

def save_uploaded_pdfs(files: List[UploadFile]) -> List[str]:
    """
    Saves uploaded PDF files to the uploads folder.

    Args:
        files: List of UploadFile objects from FastAPI.

    Returns:
        List of saved filenames.
    """
    os.makedirs(UPLOAD_DIR, exist_ok=True)   #Ensure upload dir exists
    saved_files = []                        # Get the original file name from the UploadFile object

    for file in files:            # Loop through each uploaded file
        filename = file.filename

        # Validate file extension to ensure only PDFs are accepted
        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(status_code=400, detail=f"Invalid file type{filename}. Only pdfs are allowed.")
        
        file_path = os.path.join(UPLOAD_DIR, filename)
        
        try:
            # Open the destination file in write-binary mode and copy the uploaded content
            with open(file_path, "wb") as f:       #Saving file to disk
                shutil.copyfileobj(file.file, f)
        
            saved_files.append(filename)

        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error saving {filename}: {str(e)}")
    
    return saved_files