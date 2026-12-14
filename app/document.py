
from fastapi import APIRouter, UploadFile, File, HTTPException
from pypdf import PdfReader
from io import BytesIO
import json

from app.chunker import split_text
from app.embedding import generate_embeddings
from app.vector_store import (
    save_vector_store,
    delete_document_from_vector_store,
    METADATA_PATH
)

router = APIRouter(prefix="/documents", tags=["Documents"])


@router.get("/list")
def list_documents():

    if not METADATA_PATH.exists():
        return {
            "total_documents": 0,
            "total_chunks": 0,
            "documents": []
        }

    with open(METADATA_PATH, "r", encoding="utf-8") as metadata_file:
        metadata = json.load(metadata_file)

    filenames = sorted(set(item["filename"] for item in metadata))

    documents = []

    for filename in filenames:
        chunks = [
            item for item in metadata
            if item["filename"] == filename
        ]

        documents.append({
            "filename": filename,
            "total_chunks": len(chunks)
        })

    return {
        "total_documents": len(documents),
        "total_chunks": len(metadata),
        "documents": documents
    }



@router.post("/upload")
async def upload_documents(files: list[UploadFile] = File(...)):

    if not files:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one PDF"
        )

    # Load existing filenames
    existing_filenames = set()

    if METADATA_PATH.exists():
        with open(METADATA_PATH, "r", encoding="utf-8") as metadata_file:
            metadata = json.load(metadata_file)

        existing_filenames = {
            item["filename"].casefold()
            for item in metadata
        }

    results = []

    for uploaded_file in files:
        filename = uploaded_file.filename or "unknown.pdf"

        try:
            if not filename.lower().endswith(".pdf"):
                results.append({
                    "filename": filename,
                    "status": "failed",
                    "message": "Only PDF files are supported"
                })
                continue

            if filename.casefold() in existing_filenames:
                results.append({
                    "filename": filename,
                    "status": "skipped",
                    "message": "Document already exists"
                })
                continue

            content = await uploaded_file.read()

            if not content:
                results.append({
                    "filename": filename,
                    "status": "failed",
                    "message": "Uploaded file is empty"
                })
                continue

            pdf = PdfReader(BytesIO(content))

            extracted_text = "\n".join(
                page.extract_text() or ""
                for page in pdf.pages
            )

            chunks = split_text(
                extracted_text,
                chunk_size=1000,
                overlap=200
            )

            if not chunks:
                results.append({
                    "filename": filename,
                    "status": "failed",
                    "message": "No readable text found in PDF"
                })
                continue

            embeddings = generate_embeddings(chunks)

            stored_vectors = save_vector_store(
                chunks,
                embeddings,
                filename
            )

            existing_filenames.add(filename.casefold())

            results.append({
                "filename": filename,
                "status": "success",
                "total_pages": len(pdf.pages),
                "total_chunks": len(chunks),
                "total_vectors_in_store": stored_vectors
            })

        except Exception as error:
            results.append({
                "filename": filename,
                "status": "failed",
                "message": str(error)
            })

    return {
        "total_files_received": len(files),
        "successful_uploads": sum(
            1 for item in results if item["status"] == "success"
        ),
        "failed_uploads": sum(
            1 for item in results if item["status"] == "failed"
        ),
        "skipped_uploads": sum(
            1 for item in results if item["status"] == "skipped"
        ),
        "results": results
    }


    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )

    # Check duplicate filename
    if METADATA_PATH.exists():

        with open(METADATA_PATH, "r", encoding="utf-8") as metadata_file:
            metadata = json.load(metadata_file)

        existing_filenames = {
            item["filename"].casefold()
            for item in metadata
        }

        if file.filename.casefold() in existing_filenames:
            raise HTTPException(
                status_code=409,
                detail=f"Document '{file.filename}' already exists."
            )

    # Read uploaded PDF
    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    try:
        pdf = PdfReader(BytesIO(content))

        extracted_text = "\n".join(
            page.extract_text() or "" for page in pdf.pages
        )

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Unable to read PDF document"
        )

    chunks = split_text(
        extracted_text,
        chunk_size=1000,
        overlap=200
    )

    if not chunks:
        raise HTTPException(
            status_code=400,
            detail="No readable text found in PDF"
        )

    embeddings = generate_embeddings(chunks)

    stored_vectors = save_vector_store(
        chunks,
        embeddings,
        file.filename
    )

    return {
        "filename": file.filename,
        "total_pages": len(pdf.pages),
        "extracted_characters": len(extracted_text),
        "total_chunks": len(chunks),
        "vectors_stored": stored_vectors,
        "first_chunk": chunks[0]["text"]
    }
    
    
@router.delete("/{filename}")
def delete_document(filename: str):

    if not filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF filenames are supported"
        )

    try:
        result = delete_document_from_vector_store(filename)

        if not result["deleted"]:
            raise HTTPException(
                status_code=404,
                detail=result["message"]
            )

        return result

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to delete document. Check server logs."
        )

