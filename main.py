from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
import time
import os

app = FastAPI()

# PDF that will always be returned
OUTPUT_PDF = "receipt_images_clean.pdf"



@app.post("/process-pdf")
def process_pdf(file: UploadFile = File(...)):
    """
    Accept any PDF upload.
    Wait for 10 seconds.
    Return the predefined PDF.
    """

    # Validate file type
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    # Check if the output PDF exists
    if not os.path.exists(OUTPUT_PDF):
        raise HTTPException(
            status_code=404,
            detail=f"{OUTPUT_PDF} not found."
        )

    print("Request received. Waiting for 10 seconds...")

    # Force 10-second delay
    time.sleep(10)

    print("Returning PDF response.")

    return FileResponse(
        path=OUTPUT_PDF,
        media_type="application/pdf",
        filename="output.pdf"
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )