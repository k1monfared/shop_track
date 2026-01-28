"""PaddleOCR integration for text extraction from receipts."""
from paddleocr import PaddleOCR
from PIL import Image
import numpy as np
import cv2
from typing import List, Tuple
import io


class PaddleOCRExtractor:
    """Wrapper for PaddleOCR text extraction."""

    def __init__(self, lang='en'):
        """Initialize PaddleOCR with specified language."""
        self.ocr = PaddleOCR(
            use_angle_cls=True,
            lang=lang,
            show_log=False
        )

    def extract_text(self, image_bytes: bytes) -> str:
        """
        Extract text from receipt image.

        Args:
            image_bytes: Raw image data

        Returns:
            Extracted text as string
        """
        # Convert bytes to numpy array
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        # Preprocess image
        img = self._preprocess_image(img)

        # Run OCR
        result = self.ocr.ocr(img, cls=True)

        # Extract text from results
        if result is None or len(result) == 0:
            return ""

        # PaddleOCR returns list of lists of detections
        text_lines = []
        for line in result[0]:  # result[0] contains the detections
            if line and len(line) > 1:
                text_lines.append(line[1][0])  # line[1][0] is the detected text

        return "\n".join(text_lines)

    def extract_structured(self, image_bytes: bytes) -> List[Tuple[str, float]]:
        """
        Extract text with confidence scores.

        Args:
            image_bytes: Raw image data

        Returns:
            List of (text, confidence) tuples
        """
        # Convert bytes to numpy array
        nparr = np.frombuffer(image_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        # Preprocess image
        img = self._preprocess_image(img)

        # Run OCR
        result = self.ocr.ocr(img, cls=True)

        if result is None or len(result) == 0:
            return []

        # Extract text and confidence
        structured_results = []
        for line in result[0]:
            if line and len(line) > 1:
                text = line[1][0]
                confidence = line[1][1]
                structured_results.append((text, confidence))

        return structured_results

    def _preprocess_image(self, img: np.ndarray) -> np.ndarray:
        """
        Preprocess receipt image for better OCR accuracy.

        Args:
            img: OpenCV image array

        Returns:
            Preprocessed image
        """
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Apply denoising
        denoised = cv2.fastNlMeansDenoising(gray)

        # Enhance contrast
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(denoised)

        # Apply adaptive thresholding
        thresh = cv2.adaptiveThreshold(
            enhanced, 255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            11, 2
        )

        # Convert back to BGR for PaddleOCR
        return cv2.cvtColor(thresh, cv2.COLOR_GRAY2BGR)
