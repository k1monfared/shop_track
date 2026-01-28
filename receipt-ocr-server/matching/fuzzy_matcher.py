"""Fuzzy matching for receipt-to-transaction linking."""
from rapidfuzz import fuzz
from datetime import datetime, timedelta
from typing import List, Dict, Any
import re


class ReceiptMatcher:
    """Match receipts to transactions using fuzzy logic."""

    def __init__(self, date_window_days: int = 2, confidence_threshold: float = 0.85):
        """
        Initialize matcher with configuration.

        Args:
            date_window_days: Number of days before/after receipt date to search
            confidence_threshold: Minimum confidence score for automatic matching
        """
        self.date_window_days = date_window_days
        self.confidence_threshold = confidence_threshold

    def find_matches(
        self,
        receipt: Dict[str, Any],
        transactions: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Match receipt to transactions using multiple criteria.

        Args:
            receipt: Receipt data with keys: total, date, merchant
            transactions: List of transactions with keys: id, amount, date, payee

        Returns:
            List of match results sorted by confidence (highest first)
        """
        matches = []

        receipt_date = self._parse_date(receipt.get('date'))
        receipt_total = abs(float(receipt.get('total', 0)))
        receipt_merchant = receipt.get('merchant', '')

        for txn in transactions:
            # Parse transaction data
            txn_date = self._parse_date(txn.get('date'))
            txn_amount = abs(float(txn.get('amount', 0)))
            txn_payee = txn.get('payee', '')

            # Amount matching (exact or within 1% variance)
            amount_diff = abs(receipt_total - txn_amount)
            amount_match = amount_diff < (receipt_total * 0.01)

            if not amount_match:
                continue

            # Date window check
            if receipt_date and txn_date:
                date_diff = abs((receipt_date - txn_date).days)
                if date_diff > self.date_window_days:
                    continue
            else:
                date_diff = 0

            # Fuzzy merchant matching
            merchant_score = self._calculate_merchant_similarity(
                receipt_merchant, txn_payee
            )

            # Skip low similarity matches
            if merchant_score < 50:
                continue

            # Calculate overall confidence
            confidence = self._calculate_confidence(
                amount_diff, receipt_total, date_diff, merchant_score
            )

            matches.append({
                'transaction_id': txn.get('id'),
                'score': merchant_score,
                'confidence': confidence,
                'amount_diff': amount_diff,
                'date_diff_days': date_diff,
                'merchant_similarity': merchant_score
            })

        # Sort by confidence (highest first)
        return sorted(matches, key=lambda x: x['confidence'], reverse=True)

    def _calculate_merchant_similarity(self, merchant1: str, merchant2: str) -> float:
        """
        Calculate similarity between two merchant names.

        Uses multiple fuzzy matching algorithms and normalization.

        Args:
            merchant1: First merchant name
            merchant2: Second merchant name

        Returns:
            Similarity score (0-100)
        """
        # Normalize both names
        norm1 = self.normalize_merchant(merchant1)
        norm2 = self.normalize_merchant(merchant2)

        # Try multiple matching algorithms
        ratio = fuzz.ratio(norm1, norm2)
        partial_ratio = fuzz.partial_ratio(norm1, norm2)
        token_sort = fuzz.token_sort_ratio(norm1, norm2)
        token_set = fuzz.token_set_ratio(norm1, norm2)

        # Return the best score
        return max(ratio, partial_ratio, token_sort, token_set)

    def normalize_merchant(self, name: str) -> str:
        """
        Normalize merchant name by removing noise.

        Args:
            name: Raw merchant name

        Returns:
            Normalized name
        """
        if not name:
            return ""

        # Convert to uppercase
        name = name.upper()

        # Remove common suffixes
        name = re.sub(r'\b(LLC|INC|CORP|LTD|CO|COMPANY|CORPORATION)\b', '', name)

        # Remove store numbers (e.g., #123, STORE 456)
        name = re.sub(r'#\d+', '', name)
        name = re.sub(r'\bSTORE\s+\d+\b', '', name)

        # Remove location identifiers
        name = re.sub(r'\b\d{5}\b', '', name)  # ZIP codes

        # Remove special characters except spaces
        name = re.sub(r'[^\w\s]', ' ', name)

        # Remove extra whitespace
        name = ' '.join(name.split())

        return name.strip()

    def _calculate_confidence(
        self,
        amount_diff: float,
        receipt_total: float,
        date_diff: int,
        merchant_score: float
    ) -> float:
        """
        Calculate overall confidence score for a match.

        Weights:
        - Amount accuracy: 40%
        - Date proximity: 30%
        - Merchant similarity: 30%

        Args:
            amount_diff: Absolute difference in amounts
            receipt_total: Total amount on receipt
            date_diff: Days between receipt and transaction
            merchant_score: Merchant name similarity (0-100)

        Returns:
            Confidence score (0-1)
        """
        # Amount accuracy (1.0 = exact, 0.0 = off by 1%)
        if receipt_total > 0:
            amount_accuracy = 1.0 - (amount_diff / (receipt_total * 0.01))
            amount_accuracy = max(0.0, min(1.0, amount_accuracy))
        else:
            amount_accuracy = 0.0

        # Date proximity (1.0 = same day, decreases linearly)
        date_score = max(0.0, 1.0 - (date_diff / self.date_window_days))

        # Merchant similarity (normalize to 0-1)
        merchant_normalized = merchant_score / 100.0

        # Weighted average
        confidence = (
            0.4 * amount_accuracy +
            0.3 * date_score +
            0.3 * merchant_normalized
        )

        return confidence

    def _parse_date(self, date_value: Any) -> datetime | None:
        """
        Parse various date formats to datetime object.

        Args:
            date_value: Date string, datetime object, or None

        Returns:
            datetime object or None if parsing fails
        """
        if isinstance(date_value, datetime):
            return date_value

        if isinstance(date_value, str):
            try:
                # Try ISO format first
                return datetime.fromisoformat(date_value.replace('Z', '+00:00'))
            except:
                try:
                    # Try common formats
                    for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y', '%Y/%m/%d']:
                        try:
                            return datetime.strptime(date_value, fmt)
                        except:
                            continue
                except:
                    pass

        return None

    def is_high_confidence_match(self, match: Dict[str, Any]) -> bool:
        """
        Check if a match meets the confidence threshold.

        Args:
            match: Match result dictionary

        Returns:
            True if confidence is above threshold
        """
        return match.get('confidence', 0.0) >= self.confidence_threshold
