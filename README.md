# IEEE Application Form API

A Flask-based REST API for managing IEEE membership applications with file upload support.

## Features

- Submit membership applications with CV upload
- Retrieve all applications or specific application by ID
- SQLite database for data persistence
- File upload handling for CVs
- CORS enabled for cross-origin requests
- Production-ready configuration

## Tech Stack

- **Framework**: Flask 3.1.2
- **Database**: SQLAlchemy with SQLite
- **Server**: Gunicorn (production)
- **CORS**: Flask-CORS

## Quick Start

### Prerequisites

- Python 3.11+
- pip

### Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd <project-directory>
```

2. Create and activate virtual environment:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure environment variables:

```bash
# Copy example environment file
copy .env.example .env

# Edit .env and update values
```

5. Run the application:

```bash
# Development
python app.py

# Production
gunicorn app:app
```

The API will be available at `http://localhost:5000`

## Environment Variables

Create a `.env` file in the root directory:

```env
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///applications.db
PORT=5000
MAX_CONTENT_LENGTH=16777216
ALLOWED_EXTENSIONS=pdf,doc,docx
CORS_ORIGINS=*
```

## API Documentation

### Base URL

```
http://localhost:5000
```

### Endpoints

---

#### 1. Get API Information

Get basic API information and available endpoints.

**Endpoint**: `GET /`

**Response**:

```json
{
  "message": "IEEE Application Form API",
  "endpoints": {
    "POST /api/applications": "Submit new application",
    "GET /api/applications": "Get all applications",
    "GET /api/applications/<id>": "Get specific application"
  }
}
```

**Status Codes**:

- `200 OK`: Success

---

#### 2. Submit New Application

Submit a new IEEE membership application with optional CV upload.

**Endpoint**: `POST /api/applications`

**Content-Type**: `multipart/form-data`

**Request Body**:

| Field    | Type   | Required | Description                    |
| -------- | ------ | -------- | ------------------------------ |
| fullName | string | Yes      | Applicant's full name          |
| email    | string | Yes      | Applicant's email address      |
| phone    | string | Yes      | Applicant's phone number       |
| faculty  | string | Yes      | Applicant's faculty/department |
| cvFile   | file   | No       | CV file (PDF, DOC, DOCX)       |

**Example Request** (cURL):

```bash
curl -X POST http://localhost:5000/api/applications \
  -F "fullName=John Doe" \
  -F "email=john.doe@example.com" \
  -F "phone=+1234567890" \
  -F "faculty=Computer Science" \
  -F "cvFile=@/path/to/cv.pdf"
```

**Example Request** (JavaScript/Fetch):

```javascript
const formData = new FormData();
formData.append("fullName", "John Doe");
formData.append("email", "john.doe@example.com");
formData.append("phone", "+1234567890");
formData.append("faculty", "Computer Science");
formData.append("cvFile", fileInput.files[0]);

fetch("http://localhost:5000/api/applications", {
  method: "POST",
  body: formData,
})
  .then((response) => response.json())
  .then((data) => console.log(data));
```

**Success Response** (`201 Created`):

```json
{
  "message": "Application submitted successfully",
  "application": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "fullName": "John Doe",
    "email": "john.doe@example.com",
    "phone": "+1234567890",
    "faculty": "Computer Science",
    "cvFile": "550e8400-e29b-41d4-a716-446655440000_cv.pdf",
    "submittedAt": "2025-11-16T10:30:00.000000",
    "status": "pending"
  }
}
```

**Error Response** (`400 Bad Request`):

```json
{
  "error": "Missing required field: email"
}
```

**Error Response** (`500 Internal Server Error`):

```json
{
  "error": "Error message details"
}
```

**Status Codes**:

- `201 Created`: Application submitted successfully
- `400 Bad Request`: Missing required fields
- `500 Internal Server Error`: Server error

---

#### 3. Get All Applications

Retrieve all submitted applications.

**Endpoint**: `GET /api/applications`

**Example Request** (cURL):

```bash
curl -X GET http://localhost:5000/api/applications
```

**Example Request** (JavaScript/Fetch):

```javascript
fetch("http://localhost:5000/api/applications")
  .then((response) => response.json())
  .then((data) => console.log(data));
```

**Success Response** (`200 OK`):

```json
{
  "total": 2,
  "applications": [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "fullName": "John Doe",
      "email": "john.doe@example.com",
      "phone": "+1234567890",
      "faculty": "Computer Science",
      "cvFile": "550e8400-e29b-41d4-a716-446655440000_cv.pdf",
      "submittedAt": "2025-11-16T10:30:00.000000",
      "status": "pending"
    },
    {
      "id": "660e8400-e29b-41d4-a716-446655440001",
      "fullName": "Jane Smith",
      "email": "jane.smith@example.com",
      "phone": "+1234567891",
      "faculty": "Electrical Engineering",
      "cvFile": null,
      "submittedAt": "2025-11-16T11:00:00.000000",
      "status": "pending"
    }
  ]
}
```

**Error Response** (`500 Internal Server Error`):

```json
{
  "error": "Error message details"
}
```

**Status Codes**:

- `200 OK`: Success
- `500 Internal Server Error`: Server error

---

#### 4. Get Application by ID

Retrieve a specific application by its unique ID.

**Endpoint**: `GET /api/applications/<id>`

**URL Parameters**:

- `id` (string): The unique UUID of the application

**Example Request** (cURL):

```bash
curl -X GET http://localhost:5000/api/applications/550e8400-e29b-41d4-a716-446655440000
```

**Example Request** (JavaScript/Fetch):

```javascript
const applicationId = "550e8400-e29b-41d4-a716-446655440000";
fetch(`http://localhost:5000/api/applications/${applicationId}`)
  .then((response) => response.json())
  .then((data) => console.log(data));
```

**Success Response** (`200 OK`):

```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "fullName": "John Doe",
  "email": "john.doe@example.com",
  "phone": "+1234567890",
  "faculty": "Computer Science",
  "cvFile": "550e8400-e29b-41d4-a716-446655440000_cv.pdf",
  "submittedAt": "2025-11-16T10:30:00.000000",
  "status": "pending"
}
```

**Error Response** (`404 Not Found`):

```json
{
  "error": "Application not found"
}
```

**Error Response** (`500 Internal Server Error`):

```json
{
  "error": "Error message details"
}
```

**Status Codes**:

- `200 OK`: Application found
- `404 Not Found`: Application not found
- `500 Internal Server Error`: Server error

---

#### 5. Download/View CV File

Download or view an uploaded CV file.

**Endpoint**: `GET /api/uploads/<filename>`

**URL Parameters**:

- `filename` (string): The CV filename (obtained from application data)

**Example Request** (cURL):

```bash
curl -X GET http://localhost:5000/api/uploads/550e8400-e29b-41d4-a716-446655440000_cv.pdf
```

**Example Request** (Browser):

```
http://localhost:5000/api/uploads/550e8400-e29b-41d4-a716-446655440000_cv.pdf
```

**Example Request** (JavaScript/Fetch):

```javascript
const cvFileUrl = "/api/uploads/550e8400-e29b-41d4-a716-446655440000_cv.pdf";

// Download file
fetch(`http://localhost:5000${cvFileUrl}`)
  .then((response) => response.blob())
  .then((blob) => {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = "cv.pdf";
    a.click();
  });

// Or open in new tab
window.open(`http://localhost:5000${cvFileUrl}`, "_blank");
```

**Success Response** (`200 OK`):

- Returns the file content with appropriate Content-Type header
- PDF files can be viewed directly in browser
- Other files will download

**Error Response** (`404 Not Found`):

```json
{
  "error": "File not found"
}
```

**Status Codes**:

- `200 OK`: File found and returned
- `404 Not Found`: File not found
- `500 Internal Server Error`: Server error

**Note**: The `cvFileUrl` field is automatically included in application responses for easy access.

---

## Data Models

### Application

| Field       | Type              | Description                                      |
| ----------- | ----------------- | ------------------------------------------------ |
| id          | string (UUID)     | Unique identifier                                |
| fullName    | string            | Applicant's full name                            |
| email       | string            | Applicant's email                                |
| phone       | string            | Applicant's phone number                         |
| faculty     | string            | Applicant's faculty/department                   |
| cvFile      | string (nullable) | Filename of uploaded CV                          |
| cvFileUrl   | string (nullable) | URL to download/view CV (e.g., /api/uploads/...) |
| submittedAt | datetime          | Submission timestamp (ISO 8601)                  |
| status      | string            | Application status (default: "pending")          |

---

## File Upload

### Supported File Types

- PDF (.pdf)
- Microsoft Word (.doc, .docx)

### File Size Limit

- Maximum: 16MB (configurable via `MAX_CONTENT_LENGTH`)

### File Storage

- Uploaded files are stored in the `uploads/` directory
- Files are renamed with UUID prefix to prevent conflicts
- Format: `{uuid}_{original_filename}`

---

## Deployment

### Heroku

1. Create a new Heroku app:

```bash
heroku create your-app-name
```

2. Set environment variables:

```bash
heroku config:set SECRET_KEY=your-secret-key
heroku config:set FLASK_ENV=production
```

3. Deploy:

```bash
git push heroku main
```

### Railway

1. Connect your GitHub repository
2. Set environment variables in Railway dashboard
3. Deploy automatically on push

### Docker

Create a `Dockerfile`:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["gunicorn", "app:app", "--bind", "0.0.0.0:5000"]
```

Build and run:

```bash
docker build -t ieee-api .
docker run -p 5000:5000 ieee-api
```

---

## Error Handling

All endpoints return JSON responses with appropriate HTTP status codes:

- `200 OK`: Successful GET request
- `201 Created`: Successful POST request
- `400 Bad Request`: Invalid request data
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

Error response format:

```json
{
  "error": "Error description"
}
```

---

## Security Considerations

1. **Secret Key**: Change `SECRET_KEY` in production
2. **CORS**: Configure `CORS_ORIGINS` to specific domains in production
3. **File Upload**: Validate file types and sizes
4. **Database**: Use PostgreSQL or MySQL for production instead of SQLite
5. **HTTPS**: Always use HTTPS in production
6. **Input Validation**: Validate and sanitize all user inputs
7. **Rate Limiting**: Consider adding rate limiting for production

---

## Development

### Project Structure

```
.
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── Procfile              # Process file for deployment
├── runtime.txt           # Python version specification
├── .env                  # Environment variables (not in git)
├── .env.example          # Example environment variables
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── uploads/              # Uploaded files directory
│   └── .gitkeep
└── venv/                 # Virtual environment (not in git)
```

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-flask

# Run tests
pytest
```

---

## License

[Your License Here]

## Support

For issues and questions, please open an issue on GitHub or contact [your-email@example.com]

---

## Changelog

### Version 1.0.0 (2025-11-16)

- Initial release
- Basic CRUD operations for applications
- File upload support
- SQLite database integration
- Production-ready configuration
