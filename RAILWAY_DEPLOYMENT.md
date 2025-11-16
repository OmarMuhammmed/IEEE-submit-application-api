# Railway Deployment Guide

## Prerequisites

1. GitHub account
2. Railway account (sign up at https://railway.app)
3. Git installed locally

## Step 1: Prepare Your Repository

1. Initialize git repository (if not already done):

```bash
git init
git add .
git commit -m "Initial commit - IEEE Application API"
```

2. Create a new repository on GitHub

3. Push your code to GitHub:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy to Railway

### Option A: Deploy via Railway Dashboard (Recommended)

1. Go to https://railway.app and sign in

2. Click "New Project"

3. Select "Deploy from GitHub repo"

4. Authorize Railway to access your GitHub account

5. Select your repository

6. Railway will automatically detect it's a Python app and start deploying

### Option B: Deploy via Railway CLI

1. Install Railway CLI:

```bash
# Windows (PowerShell)
iwr https://railway.app/install.ps1 | iex

# Mac/Linux
curl -fsSL https://railway.app/install.sh | sh
```

2. Login to Railway:

```bash
railway login
```

3. Initialize Railway project:

```bash
railway init
```

4. Deploy:

```bash
railway up
```

## Step 3: Configure Environment Variables

After deployment, set environment variables in Railway dashboard:

1. Go to your project in Railway dashboard

2. Click on your service

3. Go to "Variables" tab

4. Add the following variables:

```
SECRET_KEY=your-production-secret-key-here-make-it-long-and-random
FLASK_ENV=production
CORS_ORIGINS=*
MAX_CONTENT_LENGTH=16777216
```

**Important**: Generate a strong SECRET_KEY. You can use:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Step 4: Configure Domain (Optional)

1. In Railway dashboard, go to "Settings" tab

2. Under "Domains", click "Generate Domain"

3. Railway will provide a free domain like: `your-app.up.railway.app`

4. Or add your custom domain

## Step 5: Verify Deployment

1. Once deployed, Railway will provide a URL

2. Test the API:

```bash
curl https://your-app.up.railway.app/
```

3. You should see:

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

## Step 6: Test Your Deployed API

Use the test script with your Railway URL:

```python
# Update BASE_URL in test_api.py
BASE_URL = "https://your-app.up.railway.app"
```

Then run:

```bash
python test_api.py
```

## Database Considerations

### Current Setup (SQLite)

- Works for development and small-scale production
- Data persists in Railway's volume storage
- Limited to single instance

### Upgrade to PostgreSQL (Recommended for Production)

1. In Railway dashboard, click "New" → "Database" → "Add PostgreSQL"

2. Railway will automatically create a PostgreSQL database and set `DATABASE_URL`

3. Update your code to handle PostgreSQL connection string:

```python
# In app.py, update database configuration
database_url = os.environ.get('DATABASE_URL', f'sqlite:///{os.path.join(BASE_DIR, "applications.db")}')

# Fix for Railway PostgreSQL URL (postgres:// → postgresql://)
if database_url.startswith('postgres://'):
    database_url = database_url.replace('postgres://', 'postgresql://', 1)

app.config['SQLALCHEMY_DATABASE_URI'] = database_url
```

4. Add psycopg2 to requirements.txt:

```
psycopg2-binary==2.9.9
```

5. Redeploy

## Monitoring and Logs

### View Logs

1. In Railway dashboard, go to "Deployments" tab
2. Click on latest deployment
3. View real-time logs

### Or use CLI:

```bash
railway logs
```

## Continuous Deployment

Railway automatically redeploys when you push to your main branch:

```bash
git add .
git commit -m "Update feature"
git push origin main
```

Railway will detect the push and redeploy automatically.

## Troubleshooting

### Build Fails

- Check Railway logs for error messages
- Verify all dependencies are in requirements.txt
- Ensure Python version is compatible (check runtime.txt)

### App Crashes on Start

- Check environment variables are set correctly
- View logs in Railway dashboard
- Verify Procfile or railway.json configuration

### Database Issues

- If using SQLite, ensure volume is properly configured
- Consider upgrading to PostgreSQL for production
- Check DATABASE_URL environment variable

### File Upload Issues

- Railway provides ephemeral storage
- For persistent file storage, consider:
  - AWS S3
  - Cloudinary
  - Railway Volumes (for SQLite database)

## Cost

- Railway offers a free tier with:

  - $5 free credit per month
  - 500 hours of usage
  - Perfect for small projects and testing

- After free tier, pay-as-you-go pricing applies

## Security Checklist

- ✅ Set strong SECRET_KEY
- ✅ Set FLASK_ENV=production
- ✅ Configure CORS_ORIGINS to specific domains (not \*)
- ✅ Use HTTPS (Railway provides this automatically)
- ✅ Consider rate limiting for production
- ✅ Validate and sanitize all inputs
- ✅ Use PostgreSQL for production database

## Support

- Railway Documentation: https://docs.railway.app
- Railway Discord: https://discord.gg/railway
- GitHub Issues: [Your repo issues page]

---

## Quick Reference Commands

```bash
# Deploy
railway up

# View logs
railway logs

# Open in browser
railway open

# Link to existing project
railway link

# Run command in Railway environment
railway run python app.py

# View environment variables
railway variables
```
