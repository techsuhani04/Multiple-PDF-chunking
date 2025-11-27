import os
import fitz  # PyMuPDF
import json
from typing import Dict
from langchain.text_splitter import CharacterTextSplitter
from app.config import UPLOAD_DIR, CHUNKS_JSON_PATH

def process_chunks_for_all_pdfs() -> Dict:
    """
    Apply multiple chunking techniques on each uploaded PDF.
    Saving result to chunks_output.json and return the same.
    """
    final_output = {}           # Dictionary to store all PDFs and their chunked content

    for filename in os.listdir(UPLOAD_DIR):    # Iterate over all files in the upload directory
        if not filename.endswith(".pdf"):        # Skip non-PDF files
            continue

        file_path = os.path.join(UPLOAD_DIR, filename)    # Get the full path to the PDF file
        chunks_by_technique = {}       # Dictionary to store results from different chunking techniques

        # By Page
        chunks_by_technique["by_page"] = chunk_by_page(file_path)

        # Fixed Length
        chunks_by_technique["fixed_length"] = chunk_fixed_length(file_path)

        # Semantic Chunking (Para-based)
        chunks_by_technique["semantic_chunking"] = chunk_semantic_placeholder(file_path)

        final_output[filename] = {
            "chunks_by_technique": chunks_by_technique
        }

    # Save all chunk data to a JSON file
    with open(CHUNKS_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=2, ensure_ascii=False)

    return final_output


def chunk_by_page(file_path: str) -> Dict:
    """
    Splits the PDF into chunks page-wise.
    """
    pdf = fitz.open(file_path)
    output = {}
    for page_num, page in enumerate(pdf, start=1):     # Enumerate through each page in the PDF
        text = page.get_text().strip()                 # Extract and clean text from the page
        if text:
            output[f"chunk_{page_num}"] = text         # Save text chunk with key as page number
    pdf.close()
    return output


def chunk_fixed_length(file_path: str, chunk_size: int = 500, chunk_overlap: int = 50) -> Dict:
    """
    Splits the entire PDF text into fixed-length character chunks.
    """
    pdf = fitz.open(file_path)
    full_text = ""
    for page in pdf:
        full_text += page.get_text()
    pdf.close()

    # Create a text splitter that splits text by character length with optional overlap
    splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = splitter.split_text(full_text)
    return {f"chunk_{i+1}": chunk for i, chunk in enumerate(chunks)}


def chunk_semantic_placeholder(file_path: str) -> Dict:
    pdf = fitz.open(file_path)
    output = {}                       # Dictionary to store paragraph chunks
    chunk_id = 1 

    for page in pdf:
        text = page.get_text()
        paragraphs = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 100]         #Split the text into paragraphs using double newlines and filter out short ones
        for para in paragraphs:     # Iterate through valid paragraphs
            output[f"chunk_{chunk_id}"] = para
            chunk_id += 1

    pdf.close()
    return output


"""
import os
import fitz #PyMuPDF
import json 
from typing import Dict 
from langchain.text_splitter import CharacterTextSplitter
from app.config import UPLOAD_DIR, CHUNKS_JSON_PATH

UPLOAD_DIR= "app/data/uploads"

def process_chunks_for_all_pdfs() -> Dict:
    
    # Apply multiple chunking techniques on each uploaded PDF.
    # Returns a dictionary grouped by file and chunking technique.

    final_output = {}

    for filename in os.listdir(UPLOAD_DIR):
        if not filename.endswith(".pdf"):
            continue

        file_path = os.path.join(UPLOAD_DIR, filename)
        chunks_by_technique= {}

        chunks_by_technique["by_page"] = chunk_by_page(file_path)

        chunks_by_technique["fixed_length"] = chunk_fixed_length(file_path)

        chunks_by_technique["semantic_chunking"] = chunk_semantic_placeholder(file_path)

        final_output[filename] = {
            "chunks_by_technique" : chunks_by_technique
        }

         # ✅ Save all chunk data to a JSON file
        with open(CHUNKS_JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(final_output, f, indent=2, ensure_ascii=False)

    return final_output

# chunking methods
def chunk_by_page(file_path: str) -> Dict:
    
    # Splits the PDF into chunks page-wise.
    
    pdf = fitz.open(file_path)
    output = {}
    for page_num, page in enumerate(pdf, start=1):
        text = page.get_text().strip()
        if text:
            output[f"chunk_{page_num}"] = text
    pdf.close()
    return output


def chunk_fixed_length(file_path: str, chunk_size: int = 500, chunk_overlap: int = 50) -> Dict:
    
    # Splits the entire PDF text into fixed-length character chunks.
    
    pdf = fitz.open(file_path)
    full_text = ""
    for page in pdf:
        full_text += page.get_text()
    pdf.close()

    splitter = CharacterTextSplitter(
        separator="\n",
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = splitter.split_text(full_text)
    return {f"chunk_{i+1}": chunk for i, chunk in enumerate(chunks)}


def chunk_semantic_placeholder(file_path: str) -> Dict:
    
    # Placeholder for semantic chunking using Groq (can be replaced later).
    # For now, it returns the first paragraph per page.
    
    pdf = fitz.open(file_path)
    output = {}
    chunk_id = 1

    for page in pdf:
        text = page.get_text()
        paragraphs = [p.strip() for p in text.split("\n\n") if len(p.strip()) > 100]
        for para in paragraphs:
            output[f"chunk_{chunk_id}"] = para
            chunk_id += 1

    pdf.close()
    return output
"""