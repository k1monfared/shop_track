# API Documentation

Receipt OCR Server API reference.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently no authentication required. Will be added in future versions.

## Endpoints

### Health Check

```http
GET /health
```

**Response**
```json
{
  "status": "healthy",
  "timestamp": "2026-01-27T12:00:00.000Z",
  "services": {
    "ocr": "ready",
    "llm": "ready",
    "storage": "ready"
  }
}
```

---

### Process Receipt

Process receipt image and match to Actual Budget transactions.

```http
POST /api/receipts/process
```

**Parameters (multipart/form-data)**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| file | File | Yes | Receipt image (JPEG, PNG) |
| account_id | String | Yes | Actual Budget account ID |
| actual_server_url | String | No | Override server URL |
| actual_password | String | No | Override password |
| budget_id | String | No | Override budget ID |

**Example Request**

```bash
curl -X POST http://localhost:8000/api/receipts/process \
  -F "file=@receipt.jpg" \
  -F "account_id=account_abc123"
```

**Response**

```json
{
  "transaction_id": "txn_xyz789",
  "status": "matched",
  "message": "Receipt matched to existing transaction with 95% confidence.",
  "receipt_data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "file_name": "receipt.jpg",
    "merchant": "Whole Foods Market",
    "date": "2026-01-25T00:00:00",
    "total": 87.52,
    "subtotal": 82.40,
    "tax": 5.12,
    "items": [
      {
        "name": "Organic Bananas",
        "price": 3.99,
        "quantity": 1
      },
      {
        "name": "Almond Milk",
        "price": 4.99,
        "quantity": 2
      }
    ],
    "confidence": 0.95,
    "created_at": "2026-01-27T12:00:00.000Z"
  },
  "matches": [
    {
      "transaction_id": "txn_xyz789",
      "score": 98.0,
      "confidence": 0.95,
      "amount_diff": 0.00,
      "date_diff_days": 1,
      "merchant_similarity": 98.0
    }
  ]
}
```

**Status Values**

- `matched` - High confidence match found and linked
- `created` - No match found, new transaction created
- `manual_review_needed` - Potential matches found, user review required
- `error` - Processing failed

---

### Extract Receipt (Testing)

Extract receipt data without Actual Budget integration.

```http
POST /api/receipts/extract
```

**Parameters (multipart/form-data)**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| file | File | Yes | Receipt image |

**Example Request**

```bash
curl -X POST http://localhost:8000/api/receipts/extract \
  -F "file=@receipt.jpg"
```

**Response**

```json
{
  "file_name": "receipt.jpg",
  "merchant": "Target",
  "date": "2026-01-26T00:00:00",
  "total": 45.67,
  "items": [
    {"name": "Paper Towels", "price": 12.99, "quantity": 1},
    {"name": "Dish Soap", "price": 3.49, "quantity": 2}
  ],
  "confidence": 0.92,
  "raw_ocr_text": "TARGET\n01/26/2026\n..."
}
```

---

### Get Configuration

Get current server configuration.

```http
GET /api/config
```

**Response**

```json
{
  "ocr_engine": "paddleocr",
  "llm_provider": "ollama/llama3.2",
  "storage_backend": "local",
  "matching_date_window_days": 2,
  "matching_confidence_threshold": 0.85
}
```

---

## Error Responses

All endpoints return standard error format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

**HTTP Status Codes**

- `200` - Success
- `400` - Bad request (missing parameters)
- `422` - Unprocessable entity (OCR failed, invalid image)
- `500` - Server error

---

## Data Models

### ReceiptData

```typescript
{
  id: string;                    // UUID
  file_name: string;             // Original filename
  merchant: string;              // Store name
  date: string;                  // ISO 8601 date
  total: number;                 // Total amount
  subtotal?: number;             // Subtotal before tax
  tax?: number;                  // Tax amount
  tip?: number;                  // Tip amount
  items: ReceiptItem[];          // Line items
  confidence: number;            // 0-1 confidence score
  raw_ocr_text?: string;         // Raw OCR output
  created_at: string;            // ISO 8601 timestamp
}
```

### ReceiptItem

```typescript
{
  name: string;                  // Item description
  price: number;                 // Item price
  quantity: number;              // Quantity (default 1)
  category?: string;             // Optional category
}
```

### MatchResult

```typescript
{
  transaction_id: string;        // Matched transaction ID
  score: number;                 // Match score 0-100
  confidence: number;            // Overall confidence 0-1
  amount_diff: number;           // Absolute amount difference
  date_diff_days: number;        // Days between dates
  merchant_similarity: number;   // Merchant name similarity 0-100
}
```

---

## Integration Examples

### JavaScript/Fetch

```javascript
async function processReceipt(file, accountId) {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('account_id', accountId);

  const response = await fetch('http://localhost:8000/api/receipts/process', {
    method: 'POST',
    body: formData
  });

  return await response.json();
}
```

### Python/Requests

```python
import requests

def process_receipt(file_path, account_id):
    with open(file_path, 'rb') as f:
        files = {'file': f}
        data = {'account_id': account_id}

        response = requests.post(
            'http://localhost:8000/api/receipts/process',
            files=files,
            data=data
        )

    return response.json()
```

### cURL

```bash
# Process receipt
curl -X POST http://localhost:8000/api/receipts/process \
  -F "file=@/path/to/receipt.jpg" \
  -F "account_id=account_123"

# Extract only (no Actual Budget)
curl -X POST http://localhost:8000/api/receipts/extract \
  -F "file=@/path/to/receipt.jpg"
```

---

## Rate Limiting

Currently no rate limiting. Will be implemented in production.

## Webhooks

Not yet implemented. Planned for future versions.
