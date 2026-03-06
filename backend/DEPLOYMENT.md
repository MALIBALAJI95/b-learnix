# 🚀 Production Deployment Guide - B-Learnix AI Backend

Complete step-by-step guide for deploying the backend to production.

---

## 📋 Pre-Deployment Checklist

- [ ] All unit tests passing
- [ ] Security.md checklist completed
- [ ] Environment variables configured
- [ ] Database backups configured
- [ ] Monitoring setup created
- [ ] Rollback plan documented
- [ ] Team notified of deployment

---

## 🌐 Deployment Options

### Option 1: Docker (Recommended)

#### Build Docker Image
```bash
cd backend/
docker build -t b-learnix-ai:latest .
```

#### Run with Docker Compose
```bash
docker-compose up -d backend
```

#### docker-compose.yml Example
```yaml
version: '3.8'

services:
  backend:
    image: b-learnix-ai:latest
    ports:
      - "8000:8000"
    environment:
      ENV: production
      SECRET_KEY: ${SECRET_KEY}
      BACKEND_API_KEY: ${BACKEND_API_KEY}
      DEBUG: 'False'
      QDRANT_HOST: qdrant
      QDRANT_PORT: 6333
      ALLOWED_ORIGINS: ${ALLOWED_ORIGINS}
    depends_on:
      - qdrant
    restart: always
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/api/v1/health"]
      interval: 30s
      timeout: 10s
      retries: 3

  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "6333:6333"
    volumes:
      - qdrant_data:/qdrant/storage
    restart: always

volumes:
  qdrant_data:
```

### Option 2: Virtual Machine (AWS, DigitalOcean, etc.)

#### 1. SSH into VM
```bash
ssh -i your-key.pem ubuntu@your-server.com
```

#### 2. Install Dependencies
```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install Python 3.11+
sudo apt-get install python3.11 python3.11-venv python3-pip -y

# Install system dependencies
sudo apt-get install build-essential libssl-dev libffi-dev -y
```

#### 3. Setup Application
```bash
# Clone repository
git clone https://github.com/yourusername/b-learnix-ai.git
cd b-learnix-ai/backend

# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.production.example .env.production
# Edit and add your configuration
nano .env.production
```

#### 4. Setup Systemd Service
```bash
# Create service file
sudo nano /etc/systemd/system/b-learnix-backend.service
```

```ini
[Unit]
Description=B-Learnix AI Backend
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/home/ubuntu/b-learnix-ai/backend
Environment="PATH=/home/ubuntu/b-learnix-ai/backend/venv/bin"
EnvironmentFile=/home/ubuntu/b-learnix-ai/backend/.env.production
ExecStart=/home/ubuntu/b-learnix-ai/backend/venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable b-learnix-backend.service
sudo systemctl start b-learnix-backend.service

# Check status
sudo systemctl status b-learnix-backend.service
```

### Option 3: Kubernetes (Advanced)

#### Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

#### kubernetes/deployment.yaml
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: b-learnix-backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: b-learnix-backend
  template:
    metadata:
      labels:
        app: b-learnix-backend
    spec:
      containers:
      - name: backend
        image: your-registry/b-learnix-ai:latest
        ports:
        - containerPort: 8000
        env:
        - name: ENV
          value: "production"
        - name: SECRET_KEY
          valueFrom:
            secretKeyRef:
              name: b-learnix-secrets
              key: secret_key
        - name: BACKEND_API_KEY
          valueFrom:
            secretKeyRef:
              name: b-learnix-secrets
              key: api_key
        - name: DEBUG
          value: "False"
        livenessProbe:
          httpGet:
            path: /api/v1/health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /api/v1/health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: b-learnix-backend-service
spec:
  selector:
    app: b-learnix-backend
  ports:
  - protocol: TCP
    port: 8000
    targetPort: 8000
  type: LoadBalancer
```

---

## 🔀 Reverse Proxy Setup (Nginx)

### nginx.conf
```nginx
upstream backend {
    server localhost:8000;
}

server {
    listen 80;
    server_name api.yourdomain.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name api.yourdomain.com;
    
    # SSL Certificates (use Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/api.yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.yourdomain.com/privkey.pem;
    
    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "DENY" always;
    add_header X-Content-Type-Options "nosniff" always;
    
    # Proxy configuration
    location / {
        proxy_pass http://backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 60s;
        proxy_connect_timeout 60s;
        
        # CORS handling
        if ($request_method = 'OPTIONS') {
            add_header 'Access-Control-Allow-Origin' '$http_origin' always;
            add_header 'Access-Control-Allow-Methods' 'GET, POST, PUT, DELETE, OPTIONS' always;
            add_header 'Access-Control-Allow-Headers' 'DNT,User-Agent,X-Requested-With,If-Modified-Since,Cache-Control,Content-Type,Range,X-API-Key' always;
            add_header 'Access-Control-Max-Age' 1728000;
            add_header 'Content-Type' 'text/plain; charset=utf-8';
            add_header 'Content-Length' 0;
            return 204;
        }
        
        add_header 'Access-Control-Allow-Origin' '$http_origin' always;
        add_header 'Access-Control-Allow-Credentials' 'true' always;
    }
}
```

### Install Let's Encrypt Certificate
```bash
sudo apt-get install certbot python3-certbot-nginx -y
sudo certbot certonly --nginx -d api.yourdomain.com
```

---

## 📊 Monitoring & Logging Setup

### Option 1: Datadog
```bash
# Install Datadog agent
DD_AGENT_MAJOR_VERSION=7 DD_API_KEY=<your-api-key> DD_SITE="datadoghq.com" bash -c "$(curl -L https://s3.amazonaws.com/dd-agent/scripts/install_agent.sh)"
```

### Option 2: Prometheus + Grafana
```bash
# Add to backend middleware
pip install prometheus-client

# Access metrics at /metrics
```

### Option 3: ELK Stack (Elasticsearch, Logstash, Kibana)
```bash
# Install dependencies
pip install elasticsearch python-json-logger

# Logs automatically sent to Elasticsearch
```

---

## ✅ Post-Deployment Verification

### 1. Health Check
```bash
curl https://api.yourdomain.com/api/v1/health
# Expected: {"status": "healthy", ...}
```

### 2. Test Endpoint
```bash
curl -X POST https://api.yourdomain.com/api/v1/query \
  -H "X-API-Key: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "Find tools for math"}'
```

### 3. Check Logs
```bash
# Docker
docker logs b-learnix-ai-backend

# Systemd
sudo journalctl -u b-learnix-backend.service -f

# Kubernetes
kubectl logs -l app=b-learnix-backend
```

### 4. Monitor Performance
```bash
# CPU, Memory, Network usage should be within limits
docker stats b-learnix-ai-backend
```

---

## 🔄 Scaling Strategies

### Horizontal Scaling (Multiple Instances)
```bash
# Use load balancer (AWS ELB, DigitalOcean LB, nginx)
# Scale to 3-5 instances initially
# Monitor and add more as needed
```

### Vertical Scaling (Bigger Machine)
```bash
# Increase CPU/Memory
# Monitor LLM model performance
# Consider GPU for faster inference
```

### Database Optimization
```env
# Use Qdrant Cloud for managed service
QDRANT_HOST=cloud.qdrant.io
QDRANT_API_KEY=your-api-key
```

---

## 🆘 Troubleshooting

### Issue: Application won't start
```bash
# Check logs immediately
docker logs backend
systemctl status b-learnix-backend.service

# Verify environment variables
echo $SECRET_KEY
echo $QDRANT_HOST

# Test configuration
ENV=production python -c "from app.core.config import settings; print('OK')"
```

### Issue: High memory usage
```bash
# Check running processes
docker top b-learnix-ai-backend

# Reduce worker count
# Reduced: --workers 2
# From: --workers 4
```

### Issue: Slow responses
```bash
# Check database connection
curl https://qdrant.yourdomain.com:6333/health

# Monitor LLM inference time
# Check GPU availability if using CUDA
nvidia-smi
```

### Issue: CORS errors
```bash
# Verify ALLOWED_ORIGINS configuration
ENV=production python -c "from app.core.config import settings; print(settings.allowed_origins)"

# Check frontend origin matches exactly
# No trailing slashes, use https in production
```

---

## 📝 Deployment Commands Reference

### Docker Deployment
```bash
# Build
docker build -t b-learnix-ai:v1.0 .

# Deploy
docker-compose up -d backend

# Update
docker-compose down backend
docker pull b-learnix-ai:latest
docker-compose up -d backend

# Rollback
docker-compose down backend
docker run -d --name backend b-learnix-ai:v0.9
```

### Systemd Deployment
```bash
# Deploy
sudo systemctl start b-learnix-backend.service

# View status
sudo systemctl status b-learnix-backend.service

# View logs
sudo journalctl -u b-learnix-backend.service -f

# Restart
sudo systemctl restart b-learnix-backend.service

# Rollback
sudo systemctl stop b-learnix-backend.service
# Revert code changes
sudo systemctl start b-learnix-backend.service
```

---

## 📞 Support

- Documentation: [docs/API.md](../docs/API.md)
- Security: [SECURITY.md](./SECURITY.md)
- Issues: Create an issue on GitHub
- Slack: #deployment channel

---

**Last Updated:** March 2026  
**Version:** 1.0.0
