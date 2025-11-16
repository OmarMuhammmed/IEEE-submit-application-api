# Database and File Storage Explained

## What is the Database (DB)?

Your application uses **SQLite** - a simple, file-based database.

### Database File

- **Location**: `applications.db` (in your project root)
- **Type**: SQLite (lightweight, no server needed)
- **Size**: Starts small, grows with data

### What's Stored in the Database?

The database stores **application information** in a table called `Application`:

```
┌─────────────────────────────────────────────────────────────┐
│                    applications.db                          │
├──────────────┬──────────────┬──────────────┬───────────────┤
│ id           │ full_name    │ email        │ phone         │
├──────────────┼──────────────┼──────────────┼───────────────┤
│ 550e8400-... │ John Doe     │ john@ex.com  │ +1234567890   │
│ 660e8400-... │ Jane Smith   │ jane@ex.com  │ +1234567891   │
└──────────────┴──────────────┴──────────────┴───────────────┘

┌───────────────┬──────────────────────────┬─────────────────┬──────────┐
│ faculty       │ cv_file                  │ submitted_at    │ status   │
├───────────────┼──────────────────────────┼─────────────────┼──────────┤
│ Comp Science  │ 550e8400-..._cv.pdf      │ 2025-11-16...   │ pending  │
│ Engineering   │ null                     │ 2025-11-16...   │ pending  │
└───────────────┴──────────────────────────┴─────────────────┴──────────┘
```

**Note**: The database stores the **filename** of the CV, not the actual file!

---

## How CV Files Work

### File Storage

CV files are stored **separately** from the database:

```
Your Project/
├── app.py
├── applications.db          ← Database (stores info)
└── uploads/                 ← Folder (stores actual files)
    ├── 550e8400-..._cv.pdf
    ├── 660e8400-..._resume.pdf
    └── 770e8400-..._cv.docx
```

### Upload Process

1. **User uploads CV** → File is saved to `uploads/` folder
2. **Filename is generated** → `{uuid}_{original_name}` (prevents conflicts)
3. **Filename is stored** → Saved in database `cv_file` column
4. **URL is provided** → `/api/uploads/{filename}` for downloading

### Example Flow

```
User submits application with CV "my_resume.pdf"
    ↓
File saved as: "550e8400-e29b-41d4-a716-446655440000_my_resume.pdf"
    ↓
Database stores: "550e8400-e29b-41d4-a716-446655440000_my_resume.pdf"
    ↓
API returns: {
  "cvFile": "550e8400-e29b-41d4-a716-446655440000_my_resume.pdf",
  "cvFileUrl": "/api/uploads/550e8400-e29b-41d4-a716-446655440000_my_resume.pdf"
}
    ↓
User can download/view at: http://localhost:5000/api/uploads/550e8400-...pdf
```

---

## Can CV Files Be Opened?

### ✅ YES! Files can be opened/downloaded

### How to Access CV Files

#### 1. Via API Response

When you get an application, you receive:

```json
{
  "cvFile": "550e8400-e29b-41d4-a716-446655440000_cv.pdf",
  "cvFileUrl": "/api/uploads/550e8400-e29b-41d4-a716-446655440000_cv.pdf"
}
```

#### 2. Direct Browser Access

Open in browser:

```
http://localhost:5000/api/uploads/550e8400-e29b-41d4-a716-446655440000_cv.pdf
```

- **PDF files**: Open directly in browser
- **Word files**: Download automatically
- **Other files**: Download automatically

#### 3. Download via Code

**JavaScript Example:**

```javascript
// Get application
fetch("http://localhost:5000/api/applications/550e8400-...")
  .then((res) => res.json())
  .then((data) => {
    // Open CV in new tab
    if (data.cvFileUrl) {
      window.open(`http://localhost:5000${data.cvFileUrl}`, "_blank");
    }
  });
```

**Python Example:**

```python
import requests

# Get application
response = requests.get('http://localhost:5000/api/applications/550e8400-...')
app = response.json()

# Download CV
if app['cvFileUrl']:
    cv_response = requests.get(f"http://localhost:5000{app['cvFileUrl']}")
    with open('downloaded_cv.pdf', 'wb') as f:
        f.write(cv_response.content)
```

**cURL Example:**

```bash
# Download CV file
curl -O http://localhost:5000/api/uploads/550e8400-e29b-41d4-a716-446655440000_cv.pdf
```

---

## API Endpoints for Files

### Upload CV (with application)

```http
POST /api/applications
Content-Type: multipart/form-data

fullName=John Doe
email=john@example.com
phone=+1234567890
faculty=Computer Science
cvFile=<file>
```

### Download/View CV

```http
GET /api/uploads/{filename}
```

**Response**: File content with appropriate headers

- PDF: `Content-Type: application/pdf`
- Word: `Content-Type: application/vnd.openxmlformats-officedocument.wordprocessingml.document`

---

## File Security

### Current Implementation

- Files stored in `uploads/` folder
- Filenames prefixed with UUID (prevents conflicts)
- No authentication required (public access)

### Production Recommendations

1. **Add authentication** - Require login to download CVs
2. **Validate file types** - Only allow PDF, DOC, DOCX
3. **Scan for viruses** - Use antivirus API
4. **Use cloud storage** - AWS S3, Cloudinary for scalability
5. **Set file size limits** - Currently 16MB max

---

## Database vs File Storage

| Aspect         | Database (SQLite)          | File Storage (uploads/) |
| -------------- | -------------------------- | ----------------------- |
| **Stores**     | Application data, metadata | Actual CV files         |
| **Size**       | Small (KB to MB)           | Large (MB to GB)        |
| **Searchable** | Yes (SQL queries)          | No                      |
| **Backup**     | Single file                | Multiple files          |
| **Scalable**   | Limited                    | Needs cloud storage     |

---

## Viewing Your Data

### View Database

```bash
# Install SQLite browser
# Windows: Download from https://sqlitebrowser.org/

# Or use command line
sqlite3 applications.db
> SELECT * FROM application;
```

### View Files

```bash
# List uploaded files
dir uploads

# Or on Linux/Mac
ls -la uploads/
```

---

## Production Considerations

### Current Setup (Good for Development)

- ✅ SQLite database (simple, no setup)
- ✅ Local file storage (easy to test)
- ✅ No external dependencies

### Recommended for Production

- 🔄 **PostgreSQL** database (scalable, reliable)
- 🔄 **AWS S3** or **Cloudinary** (cloud file storage)
- 🔄 **CDN** for fast file delivery
- 🔄 **Authentication** for file access
- 🔄 **Backup strategy** for data and files

---

## Summary

**Database (applications.db)**

- Stores application information
- Small, fast, searchable
- Contains CV filename (not the file itself)

**File Storage (uploads/)**

- Stores actual CV files
- Accessible via `/api/uploads/{filename}`
- Can be opened/downloaded directly

**Both work together:**
Database → Points to file → File can be downloaded/viewed
