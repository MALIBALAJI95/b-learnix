# 🔒 Security Guide - B-Learnix AI Backend

This backend is **production-ready** with comprehensive security measures. This guide explains how to configure it safely for deployment.

## ✅ Security Features

| Feature | Status | Details |
|---------|--------|---------|
| **CORS Protection** | ✅ | Configurable origins, no wildcards in production |
| **Security Headers** | ✅ | X-Frame-Options, CSP, HSTS, X-Content-Type-Options |
| **API Key Auth** | ✅ | Configurable API key validation with timing attack protection |
| **Rate Limiting** | ✅ | Per-IP rate limiting (configurable) |
| **Error Handling** | ✅ | No sensitive info exposed in production |
| **Secret Management** | ✅ | Environment-based configuration |
| **Production Validation** | ✅ | Startup checks ensure safe production config |
| **HTTPS Support** | ✅ | Compatible with reverse proxies (nginx, Caddy) |

---

## 🔑 Secret Key Management

### Generate Secure Keys

```bash
# Generate SECRET_KEY (32+ characters)
python -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(32))"

# Generate BACKEND_API_KEY
python -c "import secrets; print('BACKEND_API_KEY=' + secrets.token_urlsafe(32))"
```

### Storage Options (Choose One)

#### Option 1: Environment Variables (Simple)
```bash
export SECRET_KEY="your-generated-key-here"
export BACKEND_API_KEY="your-api-key-here"
python -m uvicorn app.main:app --env production
```

#### Option 2: .env.production File (Recommended for Development)
```bash
# Create .env.production from .env.production.example
cp .env.production.example .env.production
# Edit and fill in secrets
# NEVER commit this file
```

#### Option 3: Docker Secrets (Best for Production)
```bash
# In docker-compose.yml
services:
  backend:
    environment:
      SECRET_KEY: /run/secrets/secret_key
      BACKEND_API_KEY: /run/secrets/backend_api_key
secrets:
  secret_key:
    external: true
  backend_api_key:
    external: true
```

#### Option 4: Cloud Secrets Manager (Enterprise)
```bash
# AWS Secrets Manager
aws secretsmanager get-secret-value --secret-id b-learnix/backend

# HashiCorp Vault
vault kv get secret/b-learnix/backend

# Google Cloud Secret Manager
gcloud secrets versions access latest --secret="b-learnix-backend"
```

---

## 🚀 Production Deployment Checklist

### Before Going Live

- [ ] **Set `ENV=production`**
  ```bash
  ENV=production python -m uvicorn app.main:app
  ```

- [ ] **Generate and configure `SECRET_KEY`**
  ```bash
  python -c "import secrets; print(secrets.token_urlsafe(32))"
  ```

- [ ] **Generate and configure `BACKEND_API_KEY`** (optional)
  ```bash
  python -c "import secrets; print(secrets.token_urlsafe(32))"
  ```

- [ ] **Set `DEBUG=False`** (enforced in production)
  ```env
  DEBUG=False
  ```

- [ ] **Configure `ALLOWED_ORIGINS`** (NO WILDCARDS)
  ```env
  ALLOWED_ORIGINS=https://yourdomain.com,https://app.yourdomain.com
  ```

- [ ] **Setup HTTPS/TLS**
  - Use reverse proxy (nginx, Caddy) for SSL termination
  - Enable `ENABLE_HSTS=True`
  - Use valid SSL certificates (Let's Encrypt recommended)

- [ ] **Configure database connection**
  ```env
  QDRANT_HOST=qdrant.yourdomain.com
  QDRANT_PORT=6333
  QDRANT_API_KEY=your-qdrant-api-key
  ```

- [ ] **Setup monitoring and logging**
  ```env
  LOG_LEVEL=INFO
  LOG_FORMAT=json
  LOG_DESTINATION=datadog  # or: splunk, cloudwatch, console
  ```

- [ ] **Enable rate limiting** (enabled by default)
  ```env
  RATE_LIMIT_ENABLED=True
  RATE_LIMIT_PER_MINUTE=60
  ```

- [ ] **Test all endpoints** with authentication

### Startup Validation

When `ENV=production`, the application validates:
```
❌ SECURITY ERROR: SECRET_KEY must be changed for production!
❌ SECURITY ERROR: DEBUG must be False in production!
❌ SECURITY ERROR: Wildcard CORS origins not allowed in production!
```

These errors **prevent startup** to ensure safety.

---

## 🔐 API Authentication

### Using API Key Authentication

#### 1. Set API Key in Backend
```env
BACKEND_API_KEY=your-secure-api-key
```

#### 2. Include Header in Client Requests
```bash
curl -X POST http://localhost:8000/api/v1/query \
  -H "X-API-Key: your-secure-api-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "..."}'
```

#### 3. Python Client Example
```python
import httpx

client = httpx.Client(
    headers={"X-API-Key": "your-secure-api-key"}
)
response = client.post(
    "http://localhost:8000/api/v1/query",
    json={"query": "Find tools for..."}
)
```

---

## 🛡️ Security Headers

Automatically added to all responses:

```
X-Frame-Options: DENY                    # Prevent clickjacking
X-Content-Type-Options: nosniff         # Prevent MIME sniffing
Content-Security-Policy: default-src 'self'  # XSS protection
Strict-Transport-Security: max-age=...  # Force HTTPS (production)
```

---

## 📊 Rate Limiting

### Configuration

```env
RATE_LIMIT_ENABLED=True
RATE_LIMIT_PER_MINUTE=60  # Requests per minute per IP
```

### Behavior
- Enforced per-IP address
- Returns `429 Too Many Requests` when exceeded
- In-memory by default (use Redis for distributed setup)

### For Production (Distributed Setup)
```bash
# Install Redis
pip install redis

# Update security.py to use Redis instead of in-memory
# TODO: Implement Redis rate limiter
```

---

## 🔧 Environment-Specific Configuration

### Development (`ENV=development`)
```env
ENV=development
DEBUG=True
LOG_LEVEL=DEBUG
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
BACKEND_API_KEY=  # Optional
```

### Staging (`ENV=staging`)
```env
ENV=staging
DEBUG=False
LOG_LEVEL=INFO
ALLOWED_ORIGINS=https://staging.yourdomain.com
BACKEND_API_KEY=your-staging-api-key
```

### Production (`ENV=production`)
```env
ENV=production
DEBUG=False
SECRET_KEY=generated-secure-key
LOG_LEVEL=WARNING
ALLOWED_ORIGINS=https://yourdomain.com,https://app.yourdomain.com
BACKEND_API_KEY=your-production-api-key
ENABLE_HSTS=True
```

---

## 🚨 Common Security Mistakes (Don't Do These!)

❌ **Committing .env files**
```bash
# WRONG
git add .env
git commit -m "Add configuration"

# RIGHT
git add .env.example
echo ".env" >> .gitignore
```

❌ **Using `allow_origins=["*"]` in production**
```python
# WRONG
app.add_middleware(CORSMiddleware, allow_origins=["*"])

# RIGHT
app.add_middleware(CORSMiddleware, allow_origins=settings.allowed_origins)
```

❌ **Exposing error details in production**
```python
# WRONG
raise HTTPException(detail=f"Database error: {str(e)}")  # Leaks info

# RIGHT
logger.error(str(e))
raise HTTPException(detail="An error occurred")  # Safe message
```

❌ **Storing secrets in code**
```python
# WRONG
SECRET_KEY = "hardcoded-secret"

# RIGHT
SECRET_KEY = os.getenv("SECRET_KEY")
```

❌ **Using weak SECRET_KEY**
```python
# WRONG
SECRET_KEY = "password123"

# RIGHT
SECRET_KEY = "kL9-mK_x8Qz-Pq.2JvHx.9_R"  # From secrets.token_urlsafe()
```

---

## 📝 Logging & Monitoring

### View Logs
```bash
# Development (colored, human-readable)
ENV=development python -m uvicorn app.main:app --log-level debug

# Production (JSON format, machine-parseable)
ENV=production python -m uvicorn app.main:app --log-level info
```

### Log Destinations
```env
LOG_DESTINATION=console           # Print to stdout
LOG_DESTINATION=file              # Write to logs/ directory
LOG_DESTINATION=datadog           # Send to Datadog
LOG_DESTINATION=splunk            # Send to Splunk
LOG_DESTINATION=cloudwatch        # Send to AWS CloudWatch
```

### Key Events Logged
```
✅ Application startup complete
❌ Production validation failed
⚠️ Rate limit exceeded for IP
🔐 API Key validated
🚪 Invalid API key attempt (security event)
```

---

## 🔄 Secrets Rotation

### Rotating SECRET_KEY
1. Generate new key: `python -c "import secrets; print(secrets.token_urlsafe(32))"`
2. Update environment variable
3. Restart application
4. Monitor for any authentication issues

### Rotating BACKEND_API_KEY
1. Generate new key
2. Update in secret manager
3. Notify API clients
4. Give clients grace period (e.g., 24 hours) with both keys
5. Disable old key after grace period

---

## 🔍 Security Testing

### Test Production Configuration
```bash
# This will fail if any production requirements aren't met
ENV=production python -c "from app.core.config import settings; print('OK')"
```

### Run Security Checks
```bash
# Install security tools
pip install bandit safety

# Check for common vulnerabilities
bandit -r app/

# Check dependencies for known vulnerabilities
safety check
```

### Test CORS
```bash
curl -H "Origin: https://evil-site.com" \
  -H "Access-Control-Request-Method: POST" \
  http://localhost:8000/ -v
# Should be rejected in production
```

### Test Rate Limiting
```bash
for i in {1..100}; do
  curl -X GET http://localhost:8000/ &
done
# After 60 requests, should get 429 Too Many Requests
```

---

## 📚 Additional Security Resources

- [OWASP API Security Top 10](https://owasp.org/www-project-api-security/)
- [FastAPI Security Documentation](https://fastapi.tiangolo.com/advanced/security/)
- [Python Secrets Module](https://docs.python.org/3/library/secrets.html)
- [NIST Password Guidelines](https://pages.nist.gov/800-63-3/)

---

## 🆘 Support & Reporting

Found a security issue? **DO NOT** create a public GitHub issue.

Instead:
1. Email: security@b-learnix.dev (if available)
2. Or contact via private channel
3. Allow 48 hours for response
4. Do not share vulnerability details publicly until patched

---

**Last Updated:** March 2026  
**Version:** 1.0.0  
**Status:** Production Ready ✅
