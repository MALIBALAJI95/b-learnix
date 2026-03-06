# 🚀 Quick Start Guide - Production Ready Backend

## For Open Source Contributors & Developers

This backend is **production-ready** and follows security best practices. Here's how to get started:

---

## 📦 Installation

### 1. **Setup Environment**
```bash
# Clone repository
git clone https://github.com/yourusername/b-learnix-ai.git
cd b-learnix-ai/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. **Configure Settings**
```bash
# Copy development configuration
cp .env.example .env

# Edit if needed (usually OK for development)
# nano .env
```

### 3. **Run Development Server**
```bash
# Start backend
python -m uvicorn app.main:app --reload --port 8000

# API docs will be available at:
# http://localhost:8000/docs
```

---

## 🔐 Production Deployment

### 1. **Prepare Production Configuration**
```bash
cp .env.production.example .env.production
```

### 2. **Generate Secrets**
```bash
# Generate SECRET_KEY
python -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(32))"

# Add to your .env.production file
```

### 3. **Validate Production Settings**
```bash
# Check everything is configured correctly
bash check_production_ready.sh
```

### 4. **Deploy**

**Option A: Docker**
```bash
docker-compose up -d backend
```

**Option B: Systemd**
```bash
sudo systemctl start b-learnix-backend.service
```

**Option C: Manual**
```bash
ENV=production python -m uvicorn app.main:app --workers 4
```

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| [SECURITY.md](#) | Security features, API key management, secrets rotation |
| [DEPLOYMENT.md](#) | Detailed deployment instructions for all platforms |
| [ARCHITECTURE.md](#) | System design, API structure, service layers |

---

## ✨ Key Features

✅ **Production Ready**
- Environment validation
- Security headers
- Error handling
- Rate limiting
- Request logging

✅ **OpenSource Friendly**
- Well-documented code
- Clear configuration
- No hardcoded secrets
- Comprehensive guides

✅ **Secure**
- API key authentication
- CORS protection
- Security headers (HSTS, CSP, X-Frame-Options)
- Secret key validation
- Rate limiting

✅ **Scalable**
- Docker support
- Kubernetes ready
- Multiple worker support
- Vector database (Qdrant)
- RAG architecture

---

## 🔑 Environment Variables

### Required (Development)
```env
# Minimal setup for local development
DEBUG=True
QDRANT_HOST=localhost
```

### Required (Production)
```env
# Complete setup for production
ENV=production
DEBUG=False
SECRET_KEY=<generated-key-here>
BACKEND_API_KEY=<optional-api-key>
ALLOWED_ORIGINS=https://yourdomain.com
QDRANT_HOST=<your-qdrant-host>
ENABLE_HSTS=True
```

See `.env.example` and `.env.production.example` for all options.

---

## 🧪 Testing

```bash
# Run tests
pytest tests/ -v

# With coverage
pytest tests/ --cov=app --cov-report=html

# Specific test
pytest tests/test_query.py -v
```

---

## 🐳 Docker Deployment

```bash
# Build image
docker build -t b-learnix-ai:latest .

# Run container
docker run -p 8000:8000 \
  -e ENV=production \
  -e SECRET_KEY=<your-key> \
  -e ALLOWED_ORIGINS=https://yourdomain.com \
  b-learnix-ai:latest
```

---

## 📊 Architecture

```
┌─────────────────────────────────────┐
│         Frontend (React)            │ Connected via CORS
├─────────────────────────────────────┤ & API Gateway
│                                     │
│      FastAPI Application            │
│  ┌───────────────────────────────┐  │
│  │ Security Headers & Validation │  │ Middleware Layer
│  ├───────────────────────────────┤  │
│  │ Authentication (API Key)      │  │
│  ├───────────────────────────────┤  │
│  │ Rate Limiting                 │  │
│  ├───────────────────────────────┤  │
│  │ API Routes (v1)               │  │
│  │  ├─ /query                    │  │ Service Layer
│  │  ├─ /health                   │  │
│  │  └─ /documents                │  │
│  ├───────────────────────────────┤  │
│  │ Business Logic Services       │  │
│  │  ├─ RAG Service               │  │
│  │  ├─ LLM Service               │  │
│  │  ├─ Embedding Service         │  │
│  │  └─ Vector Store Service      │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
              │
              ↓
     ┌─────────────────┐
     │  Qdrant Vector  │
     │    Database     │
     └─────────────────┘
```

---

## 🆘 Troubleshooting

### Backend won't start
```bash
# Check error messages
ENV=production python -c "from app.core.config import settings; print('OK')"

# If error appears:
# - Check all required env vars are set
# - Ensure SECRET_KEY is at least 32 characters
# - Verify ALLOWED_ORIGINS format (no wildcards in production)
```

### API returns 403 Forbidden
```bash
# Missing API key header
# Add to request: -H "X-API-Key: your-api-key"

# Or disable API key requirement (development only)
# env BACKEND_API_KEY="" python -m uvicorn app.main:app
```

### CORS errors in browser
```bash
# Update ALLOWED_ORIGINS to include frontend domain
# ALLOWED_ORIGINS=https://yourdomain.com

# Restart backend with new configuration
```

---

## 📞 Getting Help

- **Issues**: [GitHub Issues](https://github.com/yourusername/b-learnix-ai/issues)
- **Docs**: See [SECURITY.md](#) and [DEPLOYMENT.md](#)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/b-learnix-ai/discussions)

---

## 📝 Configuration Files Overview

| File | Purpose | Committed? |
|------|---------|-----------|
| `.env.example` | Development config template | ✅ YES |
| `.env.production.example` | Production config template | ✅ YES |
| `.env` | Your local development vars | ❌ NO (in .gitignore) |
| `.env.production` | Your production secrets | ❌ NO (in .gitignore) |

**Never commit actual `.env` or `.env.production` files!**

---

## ✅ Production Checklist

Before deploying to production:

- [ ] Generated `SECRET_KEY` using `secrets.token_urlsafe(32)`
- [ ] Set `ENV=production`
- [ ] Set `DEBUG=False`
- [ ] Configured `ALLOWED_ORIGINS` for your domain(s)
- [ ] Setup `QDRANT_HOST` to production database
- [ ] Enabled `ENABLE_HSTS=True`
- [ ] Configured logging destination
- [ ] Setup monitoring/alerting
- [ ] Tested all endpoints with curl
- [ ] Verified rate limiting works
- [ ] Checked security headers are set

Run: `bash check_production_ready.sh`

---

## 🎯 Next Steps

1. **Local Development**: Follow setup above
2. **Testing**: Run `pytest tests/ -v`
3. **Try It Out**: Visit `http://localhost:8000/docs`
4. **Then Deploy**: Use [DEPLOYMENT.md](#) guide
5. **Secure It**: Follow [SECURITY.md](#) checklist

---

**Status**: ✅ Production Ready  
**Last Updated**: March 2026  
**Version**: 1.0.0
