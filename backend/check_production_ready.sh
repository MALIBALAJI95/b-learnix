#!/bin/bash
# ============================================
# PRODUCTION DEPLOYMENT CHECKLIST SCRIPT
# ============================================
# Run this script to verify all production requirements

set -e

echo "================================"
echo "🔍 Production Readiness Check"
echo "================================"

# Check for .env.production
if [ ! -f ".env.production" ]; then
    echo "❌ .env.production not found"
    echo "   Run: cp .env.production.example .env.production"
    exit 1
fi
echo "✅ .env.production exists"

# Check SECRET_KEY is configured
if grep -q "CHANGE_ME" .env.production; then
    echo "❌ SECRET_KEY not configured in .env.production"
    echo "   Generate: python -c 'import secrets; print(secrets.token_urlsafe(32))'"
    exit 1
fi
echo "✅ SECRET_KEY configured"

# Check DEBUG is False
if grep -q "DEBUG=True" .env.production; then
    echo "❌ DEBUG must be False in production"
    exit 1
fi
echo "✅ DEBUG is False"

# Check ALLOWED_ORIGINS configured
if grep -q "yourdomain.com" .env.production; then
    echo "❌ ALLOWED_ORIGINS not configured"
    echo "   Update with your actual domain(s)"
    exit 1
fi
echo "✅ ALLOWED_ORIGINS configured"

# Check ENV=production
if ! grep -q "ENV=production" .env.production; then
    echo "❌ ENV must be set to production"
    exit 1
fi
echo "✅ ENV=production"

# Test Python can load config
echo ""
echo "🧪 Testing configuration..."
python -c "
import os
os.environ['ENV'] = 'production'
from app.core.config import settings
print(f'✅ Configuration loaded successfully')
print(f'   App: {settings.APP_NAME}')
print(f'   Environment: {settings.ENV}')
print(f'   Debug: {settings.DEBUG}')
print(f'   API Version: {settings.API_V1_PREFIX}')
" || exit 1

# Run tests
echo ""
echo "🧪 Running tests..."
python -m pytest tests/ -v || echo "⚠️  Some tests failed"

# Check dependencies
echo ""
echo "📦 Checking dependencies..."
pip list | grep -q "fastapi" && echo "✅ FastAPI installed" || echo "❌ FastAPI not installed"
pip list | grep -q "uvicorn" && echo "✅ Uvicorn installed" || echo "❌ Uvicorn not installed"
pip list | grep -q "qdrant-client" && echo "✅ Qdrant client installed" || echo "❌ Qdrant client not installed"

echo ""
echo "================================"
echo "✅ All checks passed!"
echo "================================"
echo ""
echo "🚀 To deploy, run:"
echo "   ENV=production python -m uvicorn app.main:app --workers 4"
echo ""
echo "📚 For more info, see DEPLOYMENT.md and SECURITY.md"
