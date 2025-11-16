#  API Documentation

## API Endpoints Reference

### POST /api/applications

**Submit new application**

**Request:**

- Method: `POST`
- Content-Type: `multipart/form-data`
- Body:
  - `fullName` (required): string
  - `email` (required): string
  - `phone` (required): string
  - `faculty` (required): string
  - `cvFile` (optional): file (PDF, DOC, DOCX)

**Response (201):**

```json
{
  "message": "Application submitted successfully",
  "application": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "fullName": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "faculty": "Computer Science",
    "cvFile": "550e8400-..._cv.pdf",
    "cvFileUrl": "/api/uploads/550e8400-..._cv.pdf",
    "submittedAt": "2025-11-16T10:30:00.000000",
    "status": "pending"
  }
}
```

**Error (400):**

```json
{
  "error": "Missing required field: email"
}
```

---

### GET /api/applications

**Get all applications**

**Response (200):**

```json
{
  "total": 2,
  "applications": [
    {
      "id": "550e8400-...",
      "fullName": "John Doe",
      "email": "john@example.com",
      "phone": "+1234567890",
      "faculty": "Computer Science",
      "cvFile": "550e8400-..._cv.pdf",
      "cvFileUrl": "/api/uploads/550e8400-..._cv.pdf",
      "submittedAt": "2025-11-16T10:30:00.000000",
      "status": "pending"
    }
  ]
}
```

---

### GET /api/applications/:id

**Get specific application**

**Response (200):**

```json
{
  "id": "550e8400-...",
  "fullName": "John Doe",
  "email": "john@example.com",
  "phone": "+1234567890",
  "faculty": "Computer Science",
  "cvFile": "550e8400-..._cv.pdf",
  "cvFileUrl": "/api/uploads/550e8400-..._cv.pdf",
  "submittedAt": "2025-11-16T10:30:00.000000",
  "status": "pending"
}
```

**Error (404):**

```json
{
  "error": "Application not found"
}
```

---

### GET /api/uploads/:filename

**Download/view CV file**

**Response (200):**

- Returns file content
- Content-Type: `application/pdf` or appropriate type
- Can be opened directly in browser (PDFs) or downloaded

