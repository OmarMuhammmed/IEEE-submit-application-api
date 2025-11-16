# 🚀 Railway Deployment Checklist

## ✅ Local Testing Complete

- [x] All dependencies installed
- [x] Server runs successfully on localhost:5000
- [x] All API endpoints tested and working
- [x] Database created and functioning
- [x] File upload directory created

## 📋 Pre-Deployment Steps

### 1. Push to GitHub

```bash
git push origin main
```

### 2. Go to Railway

- Visit: https://railway.app
- Sign in with GitHub

### 3. Create New Project

- Click "New Project"
- Select "Deploy from GitHub repo"
- Choose your repository
- Railway will auto-detect Python and deploy

### 4. Set Environment Variables

In Railway Dashboard → Variables tab, add:

```
SECRET_KEY=<generate-with-command-below>
FLASK_ENV=production
CORS_ORIGINS=https://ieeeocs.netlify.app
MAX_CONTENT_LENGTH=16777216
```

**Note:** For multiple domains, separate with commas:

```
CORS_ORIGINS=https://ieeeocs.netlify.app,http://localhost:3000
```

**Generate SECRET_KEY:**

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Get Your URL

- Railway auto-generates a domain
- Find it in Settings → Domains
- Format: `your-app.up.railway.app`

### 6. Test Deployed API

```bash
# Test home endpoint
curl https://your-app.up.railway.app/

# Test create application
curl -X POST https://your-app.up.railway.app/api/applications \
  -F "fullName=Test User" \
  -F "email=test@example.com" \
  -F "phone=+1234567890" \
  -F "faculty=Computer Science"

# Test get all applications
curl https://your-app.up.railway.app/api/applications
```

## 🎯 Quick Deploy Commands

```bash
# 1. Commit and push
git add .
git commit -m "Deploy to production"
git push origin main

# 2. Railway will auto-deploy!
```

## 📊 What's Deployed

- ✅ Flask API with all endpoints
- ✅ SQLite database (auto-created)
- ✅ File upload support
- ✅ CORS enabled
- ✅ Production WSGI server (Gunicorn)
- ✅ Environment variable configuration
- ✅ Auto-restart on failure

## 🔧 Post-Deployment

### Monitor Logs

Railway Dashboard → Deployments → View Logs

### Update Code

Just push to GitHub:

```bash
git push origin main
```

Railway auto-deploys on push!

### Scale Up (Optional)

- Add PostgreSQL database in Railway
- Configure custom domain
- Add monitoring/alerts

## 📝 Important Notes

1. **Database**: Currently using SQLite (good for start, upgrade to PostgreSQL for production scale)
2. **File Storage**: Files stored in Railway volume (ephemeral, consider S3 for production)
3. **Free Tier**: $5/month credit, 500 hours (perfect for testing)
4. **CORS**: Set to `*` for testing, restrict to your domain in production

## 🆘 Troubleshooting

**Build fails?**

- Check Railway logs
- Verify requirements.txt has all dependencies

**App crashes?**

- Check environment variables are set
- View logs in Railway dashboard

**Can't connect?**

- Wait 1-2 minutes for deployment to complete
- Check deployment status in Railway

## ✨ You're Ready!

Your API is production-ready and tested locally. Just push to GitHub and deploy on Railway!

**Next Step:** Push to GitHub and create Railway project!
