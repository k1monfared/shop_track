"""Receipt OCR Server - FastAPI application."""
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from datetime import datetime
from typing import Optional
import uuid
import os

from config import settings
from models.receipt import ReceiptData, ReceiptProcessResponse, MatchResult
from ocr.paddle_ocr import PaddleOCRExtractor
from llm.litellm_client import ReceiptExtractor
from matching.fuzzy_matcher import ReceiptMatcher
from actual.client import ActualBudgetClient

# Initialize FastAPI app
app = FastAPI(
    title="Receipt OCR Server",
    description="OCR and LLM-powered receipt processing for Actual Budget",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: Configure based on deployment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
ocr_extractor = PaddleOCRExtractor(lang='en')
llm_extractor = ReceiptExtractor(provider=settings.llm_provider)
matcher = ReceiptMatcher(
    date_window_days=settings.matching_date_window_days,
    confidence_threshold=settings.matching_confidence_threshold
)


@app.get("/")
async def root():
    """Health check endpoint."""
    return {
        "service": "Receipt OCR Server",
        "status": "running",
        "version": "0.1.0",
        "ocr_engine": settings.ocr_engine,
        "llm_provider": settings.llm_provider
    }


@app.get("/health")
async def health_check():
    """Detailed health check."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "services": {
            "ocr": "ready",
            "llm": "ready",
            "storage": "ready"
        }
    }


@app.post("/api/receipts/process")
async def process_receipt(
    file: UploadFile = File(...),
    account_id: str = Form(...),
    actual_server_url: Optional[str] = Form(None),
    actual_password: Optional[str] = Form(None),
    budget_id: Optional[str] = Form(None)
) -> ReceiptProcessResponse:
    """
    Process receipt image: OCR → LLM extraction → Transaction matching.

    Args:
        file: Receipt image file
        account_id: Actual Budget account ID
        actual_server_url: Override default Actual server URL
        actual_password: Override default Actual password
        budget_id: Override default budget ID

    Returns:
        Processing result with transaction ID and matches
    """
    try:
        # Use provided credentials or fall back to config
        server_url = actual_server_url or settings.actual_server_url
        password = actual_password or settings.actual_password
        budget = budget_id or settings.budget_id

        # Validate credentials
        if not all([server_url, password, budget]):
            raise HTTPException(
                status_code=400,
                detail="Missing Actual Budget credentials. Provide via form or environment."
            )

        # Read file
        file_content = await file.read()
        file_name = file.filename or f"receipt_{uuid.uuid4()}.jpg"

        # Save receipt to storage
        receipt_id = str(uuid.uuid4())
        receipt_path = os.path.join(settings.storage_path, f"{receipt_id}_{file_name}")
        os.makedirs(settings.storage_path, exist_ok=True)

        with open(receipt_path, 'wb') as f:
            f.write(file_content)

        # Step 1: OCR text extraction
        print(f"[{receipt_id}] Extracting text via OCR...")
        ocr_text = ocr_extractor.extract_text(file_content)

        if not ocr_text:
            raise HTTPException(
                status_code=422,
                detail="Could not extract text from receipt. Image may be too blurry."
            )

        # Step 2: LLM-based structured extraction
        print(f"[{receipt_id}] Extracting structured data via LLM...")
        receipt_data = llm_extractor.extract_receipt_data(ocr_text, file_name)
        receipt_data['id'] = receipt_id
        receipt_data['raw_ocr_text'] = ocr_text

        # Convert to Pydantic model for validation
        receipt_obj = ReceiptData(**receipt_data)

        # Step 3: Find matching transactions in Actual Budget
        print(f"[{receipt_id}] Searching for matching transactions...")
        actual_client = ActualBudgetClient(server_url, password, budget)

        receipt_date = datetime.fromisoformat(receipt_obj.date.replace('Z', '+00:00')) \
            if isinstance(receipt_obj.date, str) else receipt_obj.date

        candidate_transactions = await actual_client.find_matching_transactions(
            account_id,
            receipt_date,
            receipt_obj.total,
            settings.matching_date_window_days
        )

        # Step 4: Score matches
        print(f"[{receipt_id}] Found {len(candidate_transactions)} candidates, scoring matches...")
        matches = matcher.find_matches(
            receipt_obj.dict(),
            candidate_transactions
        )

        match_results = [MatchResult(**m) for m in matches]

        # Step 5: Decide action based on matches
        transaction_id = None
        status = "manual_review_needed"
        message = "No high-confidence matches found. Review suggestions or create new transaction."

        if match_results and matcher.is_high_confidence_match(matches[0]):
            # High confidence match - link to existing transaction
            best_match = match_results[0]
            transaction_id = best_match.transaction_id

            # Update transaction with receipt data
            success = await actual_client.update_transaction(
                transaction_id,
                receipt_obj.dict()
            )

            if success:
                status = "matched"
                message = f"Receipt matched to existing transaction with {best_match.confidence:.0%} confidence."
            else:
                status = "error"
                message = "Failed to update transaction with receipt data."

        elif not match_results:
            # No matches found - create new transaction
            print(f"[{receipt_id}] No matches found, creating new transaction...")
            transaction_id = await actual_client.create_transaction(
                account_id,
                receipt_obj.dict()
            )

            if transaction_id:
                status = "created"
                message = "No matching transactions found. Created new transaction."
            else:
                status = "error"
                message = "Failed to create transaction."

        # Return response
        return ReceiptProcessResponse(
            transaction_id=transaction_id,
            receipt_data=receipt_obj,
            matches=match_results,
            status=status,
            message=message
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f"Receipt processing error: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Receipt processing failed: {str(e)}"
        )


@app.post("/api/receipts/extract")
async def extract_receipt(
    file: UploadFile = File(...)
) -> dict:
    """
    Extract receipt data without Actual Budget integration (testing endpoint).

    Args:
        file: Receipt image file

    Returns:
        Extracted receipt data
    """
    try:
        # Read file
        file_content = await file.read()
        file_name = file.filename or "receipt.jpg"

        # OCR extraction
        ocr_text = ocr_extractor.extract_text(file_content)

        if not ocr_text:
            raise HTTPException(
                status_code=422,
                detail="Could not extract text from receipt."
            )

        # LLM extraction
        receipt_data = llm_extractor.extract_receipt_data(ocr_text, file_name)
        receipt_data['raw_ocr_text'] = ocr_text

        return receipt_data

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Extraction failed: {str(e)}"
        )


@app.get("/api/config")
async def get_config():
    """Get current server configuration (non-sensitive fields)."""
    return {
        "ocr_engine": settings.ocr_engine,
        "llm_provider": settings.llm_provider,
        "storage_backend": settings.storage_backend,
        "matching_date_window_days": settings.matching_date_window_days,
        "matching_confidence_threshold": settings.matching_confidence_threshold
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
