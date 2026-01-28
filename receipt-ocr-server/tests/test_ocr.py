"""Tests for OCR extraction."""
import pytest
from ocr.paddle_ocr import PaddleOCRExtractor


def test_ocr_extractor_init():
    """Test OCR extractor initialization."""
    extractor = PaddleOCRExtractor()
    assert extractor is not None
    assert extractor.ocr is not None


# TODO: Add more tests with sample receipt images
# def test_extract_text():
#     """Test text extraction from sample receipt."""
#     extractor = PaddleOCRExtractor()
#     with open('tests/fixtures/sample_receipt.jpg', 'rb') as f:
#         image_bytes = f.read()
#
#     text = extractor.extract_text(image_bytes)
#     assert len(text) > 0
#     assert 'TOTAL' in text.upper() or 'SUBTOTAL' in text.upper()
