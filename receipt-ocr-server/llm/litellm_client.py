"""LiteLLM client for receipt data extraction."""
from litellm import completion
import json
import os
from typing import Dict, Any
from datetime import datetime


class ReceiptExtractor:
    """Extract structured data from OCR text using LLM."""

    def __init__(self, provider: str = "ollama/llama3.2"):
        """
        Initialize the extractor with specified LLM provider.

        Args:
            provider: LLM provider string (e.g., "claude-3-5-sonnet", "gpt-4", "ollama/llama3.2")
        """
        self.provider = provider

        # Set API keys from environment if needed
        if "claude" in provider.lower():
            os.environ.setdefault("ANTHROPIC_API_KEY", os.getenv("ANTHROPIC_API_KEY", ""))
        elif "gpt" in provider.lower():
            os.environ.setdefault("OPENAI_API_KEY", os.getenv("OPENAI_API_KEY", ""))

    def extract_receipt_data(self, ocr_text: str, file_name: str = "receipt.jpg") -> Dict[str, Any]:
        """
        Extract structured receipt data from OCR text using LLM.

        Args:
            ocr_text: Raw text extracted from receipt via OCR
            file_name: Original filename for reference

        Returns:
            Dictionary containing structured receipt data
        """
        prompt = self._build_extraction_prompt(ocr_text)

        try:
            response = completion(
                model=self.provider,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"} if "gpt" in self.provider.lower() else None,
                temperature=0.1,  # Low temperature for consistent extraction
            )

            # Parse the response
            content = response.choices[0].message.content

            # Handle different response formats
            if isinstance(content, str):
                # Try to extract JSON from markdown code blocks
                if "```json" in content:
                    content = content.split("```json")[1].split("```")[0].strip()
                elif "```" in content:
                    content = content.split("```")[1].split("```")[0].strip()

                receipt_data = json.loads(content)
            else:
                receipt_data = content

            # Post-process and validate
            receipt_data = self._post_process_data(receipt_data, file_name)

            return receipt_data

        except Exception as e:
            print(f"LLM extraction error: {e}")
            # Return minimal valid structure on failure
            return {
                "file_name": file_name,
                "merchant": "Unknown",
                "date": datetime.now().isoformat(),
                "total": 0.0,
                "items": [],
                "confidence": 0.0,
                "error": str(e)
            }

    def _build_extraction_prompt(self, ocr_text: str) -> str:
        """Build the extraction prompt for the LLM."""
        return f"""Extract receipt information from the following OCR text and return it as valid JSON.

OCR Text:
{ocr_text}

Extract the following information:
- merchant: The store or business name (string)
- date: Transaction date in YYYY-MM-DD format
- total: Total amount paid (float, positive number)
- subtotal: Subtotal before tax (float, optional)
- tax: Tax amount (float, optional)
- tip: Tip amount if present (float, optional)
- items: List of items purchased, each with:
  - name: Item description (string)
  - price: Item price (float)
  - quantity: Number of items (integer, default 1)
- confidence: Your confidence in the extraction (float 0-1)

Return ONLY valid JSON with this exact structure:
{{
  "merchant": "Store Name",
  "date": "YYYY-MM-DD",
  "total": 0.00,
  "subtotal": 0.00,
  "tax": 0.00,
  "tip": 0.00,
  "items": [
    {{"name": "Item 1", "price": 0.00, "quantity": 1}},
    {{"name": "Item 2", "price": 0.00, "quantity": 1}}
  ],
  "confidence": 0.95
}}

Important:
- Use the most specific merchant name you can identify
- Parse dates carefully (common formats: MM/DD/YYYY, DD/MM/YYYY, YYYY-MM-DD)
- Extract all line items if possible
- Set confidence lower if OCR text is unclear or incomplete
- Return valid JSON only, no additional text or markdown
"""

    def _post_process_data(self, data: Dict[str, Any], file_name: str) -> Dict[str, Any]:
        """Post-process and validate extracted data."""
        # Add file name
        data["file_name"] = file_name

        # Ensure required fields exist
        data.setdefault("merchant", "Unknown")
        data.setdefault("items", [])
        data.setdefault("confidence", 0.5)

        # Parse date if it's a string
        if isinstance(data.get("date"), str):
            try:
                # Try to parse and standardize date format
                date_obj = datetime.fromisoformat(data["date"].replace("/", "-"))
                data["date"] = date_obj.isoformat()
            except:
                # Use current date as fallback
                data["date"] = datetime.now().isoformat()

        # Ensure total is positive
        if "total" in data:
            data["total"] = abs(float(data["total"]))

        # Validate items structure
        validated_items = []
        for item in data.get("items", []):
            if isinstance(item, dict) and "name" in item and "price" in item:
                validated_items.append({
                    "name": str(item["name"]),
                    "price": abs(float(item["price"])),
                    "quantity": int(item.get("quantity", 1))
                })
        data["items"] = validated_items

        return data
