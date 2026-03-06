# 📋 Using This Backend as a Template for New Projects

This backend is designed to be reusable across multiple projects. Follow this guide to use it as a template.

---

## 🎯 Quick Copy-Paste Structure

### Step 1: Copy the Folder Structure

```
YOUR_NEW_PROJECT/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # COPY as-is
│   │   ├── core/
│   │   │   ├── config.py          # COPY as-is
│   │   │   └── security.py        # COPY as-is
│   │   ├── api/
│   │   │   ├── deps.py            # COPY as-is
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       ├── query.py       # CUSTOMIZE for your endpoints
│   │   │       └── health.py      # COPY as-is
│   │   ├── models/
│   │   │   └── schemas.py         # CUSTOMIZE your data models
│   │   ├── services/
│   │   │   ├── rag_service.py     # CUSTOMIZE business logic
│   │   │   └── ...                # Add your own services
│   │   └── utils/
│   │       ├── logger.py          # COPY as-is
│   │       └── ...                # Add your utilities
│   ├── app.py                      # Main entry point
│   ├── requirements.txt            # UPDATE with your dependencies
│   ├── .env.example               # UPDATE with your config vars
│   ├── .env.production.example    # COPY as-is
│   ├── SECURITY.md                # COPY as-is
│   ├── DEPLOYMENT.md              # COPY as-is (or customize)
│   ├── QUICKSTART.md              # COPY as-is (or customize)
│   └── check_production_ready.sh  # COPY as-is
├── docker-compose.yml
└── README.md
```

---

## 📝 Customization Checklist

### Files to Edit

#### 1. **requirements.txt**
```bash
# Keep these (core framework)
fastapi==0.109.0
uvicorn[standard]==0.27.0
pydantic==2.5.3
pydantic-settings==2.1.0
python-dotenv==1.0.0
python-json-logger==2.0.7
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4

# Replace these based on YOUR project
# Example: If you use PostgreSQL instead of Qdrant:
# - Remove: qdrant-client==1.7.0
# - Add: sqlalchemy==2.0.0, psycopg2-binary==2.9.0

# Keep logging and security, customize services based on your needs
```

#### 2. **.env.example**
```env
# Keep these
DEBUG=True
ENV=development
SECRET_KEY=your-development-secret-key-minimum-32-characters

# Update these for YOUR project
APP_NAME=Your New Project Name
VERSION=1.0.0
API_V1_PREFIX=/api/v1

# Replace database config
# REMOVE:
# QDRANT_HOST=localhost
# QDRANT_PORT=6333

# ADD for your database:
# DATABASE_URL=postgresql://user:password@localhost:5432/your_db
# Or for MongoDB:
# MONGODB_URI=mongodb://localhost:27017/your_db
```

#### 3. **app/models/schemas.py**
```python
# REPLACE with YOUR data models
# Keep the HealthResponse and other base models
# Add YOUR project-specific models

# Example for a Todo app:
from pydantic import BaseModel, Field

class TodoItem(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
```

#### 4. **app/services/**
Replace service files with your business logic:

```python
# REMOVE: rag_service.py, embedding_service.py, llm_service.py

# ADD your services. Example for Todo app:
# - todo_service.py
# - user_service.py
# - notification_service.py

# Use same pattern:
class TodoService:
    async def get_todos(self, user_id: int):
        # Your logic
        pass
    
    async def create_todo(self, user_id: int, item: TodoCreate):
        # Your logic
        pass
```

#### 5. **app/api/v1/query.py** (Rename & Update)
```python
# Rename to match your endpoints
# Example: todo.py, user.py, product.py

# KEEP the structure:
from fastapi import APIRouter, HTTPException, status
from app.models.schemas import YourSchema, YourResponse
from app.services.your_service import your_service

router = APIRouter(prefix="/todos")

@router.post("", response_model=YourResponse)
async def create_item(request: YourSchema):
    try:
        result = await your_service.create(request)
        return result
    except Exception as e:
        logger.error(f"Error: {e}")
        raise HTTPException(status_code=500, detail="Error message")
```

#### 6. **app/core/config.py** (Usually No Changes)
```python
# Most changes already made!
# Only add NEW environment variables specific to your project:

class Settings(BaseSettings):
    # ... existing settings ...
    
    # ADD YOUR PROJECT-SPECIFIC SETTINGS:
    DATABASE_URL: str = "postgresql://..."
    ENABLE_EMAIL_NOTIFICATIONS: bool = True
    MAX_UPLOAD_SIZE: int = 10_000_000  # 10MB
```

#### 7. **app/main.py** (Usually No Changes)
```python
# This is production-ready as-is!
# Most changes already applied
# Just update app titles:

app = FastAPI(
    title="Your New Project Name",  # Change this
    description="Your project description",
    version="1.0.0"
)
```

---

## 🏗️ Architecture Template

Use this same pattern for your project:

```
Service Layer (your business logic)
    ↓
Repository/DAO Layer (database access)
    ↓
Models/Schemas (data validation)
    ↓
API Routes (endpoints)
    ↓
Middleware (security, logging)
    ↓
Core (config, security utilities)
```

---

## 📂 Complete Customization Example: Todo App

### Step 1: Create Project Structure
```bash
mkdir my-todo-app && cd my-todo-app
# Copy backend folder structure from this project
```

### Step 2: Update config.py
```python
class Settings(BaseSettings):
    APP_NAME: str = "My Todo App"
    VERSION: str = "1.0.0"
    
    # Replace Qdrant with PostgreSQL
    DATABASE_URL: str = "postgresql://user:password@localhost:5432/todos"
    
    # Keep security settings as-is
    SECRET_KEY: str = ...
```

### Step 3: Create Schemas
```python
# app/models/schemas.py

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None

class TodoCreate(TodoBase):
    pass

class Todo(TodoBase):
    id: int
    user_id: int
    completed: bool = False
    created_at: datetime
    
    class Config:
        from_attributes = True
```

### Step 4: Create Service
```python
# app/services/todo_service.py

from sqlalchemy.orm import Session
from app.models import Todo, TodoCreate

class TodoService:
    def __init__(self, db: Session):
        self.db = db
    
    async def create_todo(self, user_id: int, todo: TodoCreate) -> Todo:
        db_todo = Todo(**todo.dict(), user_id=user_id)
        self.db.add(db_todo)
        self.db.commit()
        self.db.refresh(db_todo)
        return db_todo
    
    async def get_todos(self, user_id: int) -> list[Todo]:
        return self.db.query(Todo).filter(Todo.user_id == user_id).all()
```

### Step 5: Create Routes
```python
# app/api/v1/todos.py

from fastapi import APIRouter, HTTPException, status
from app.models.schemas import Todo, TodoCreate
from app.services.todo_service import TodoService

router = APIRouter(prefix="/todos")

@router.post("", response_model=Todo)
async def create_todo(todo: TodoCreate, service: TodoService = Depends()):
    try:
        return await service.create_todo(current_user.id, todo)
    except Exception as e:
        logger.error(f"Error creating todo: {e}")
        raise HTTPException(status_code=500, detail="Failed to create todo")

@router.get("", response_model=list[Todo])
async def list_todos(service: TodoService = Depends()):
    try:
        return await service.get_todos(current_user.id)
    except Exception as e:
        logger.error(f"Error fetching todos: {e}")
        raise HTTPException(status_code=500, detail="Failed to fetch todos")
```

### Step 6: Update requirements.txt
```
# Remove
qdrant-client
sentence-transformers
torch

# Add
sqlalchemy==2.0.0
psycopg2-binary==2.9.0
python-dateutil==2.8.2

# Keep everything else
```

---

## ✅ Security Stays the Same

No matter what project you build, you get:
- ✅ Production validation
- ✅ Security headers
- ✅ API key authentication
- ✅ Rate limiting
- ✅ Error isolation
- ✅ Request logging
- ✅ Deprecating DEBUG in production

---

## 🚀 Reusable Patterns

### Pattern 1: Custom Middleware
```python
# Copy this pattern to app/main.py

@app.middleware("http")
async def custom_middleware(request: Request, call_next):
    # Do something before
    response = await call_next(request)
    # Do something after
    return response
```

### Pattern 2: Service Initialization
```python
# Copy this pattern to your services

class MyService:
    initialized = False
    
    async def initialize(self):
        if self.initialized:
            return
        # Init code here
        self.initialized = True
    
    async def close(self):
        # Cleanup code here
        self.initialized = False

my_service = MyService()
```

### Pattern 3: Error Handling
```python
# Use this in all endpoints

try:
    result = await service.do_something()
    return result
except ValueError as e:
    logger.error(f"Validation error: {e}")
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=str(e)
    )
except Exception as e:
    logger.error(f"Unexpected error: {e}")
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        detail="An error occurred"
    )
```

---

## 📚 Documentation to Update

- [ ] README.md - Update project name and description
- [ ] SECURITY.md - Can reuse as-is (or add project-specific notes)
- [ ] DEPLOYMENT.md - Can reuse as-is
- [ ] QUICKSTART.md - Update project name and setup instructions
- [ ] requirements.txt - Update dependencies

---

## 🔄 Upgrade Path

When B-Learnix AI backend gets updates:

```bash
# 1. Compare files
diff original-b-learnix/app/core/config.py your-project/app/core/config.py

# 2. If many changes:
# - Backup your version
# - Copy new version
# - Re-apply your customizations

# 3. Test thoroughly
pytest tests/
```

---

## ❓ Template FAQ

**Q: Can I remove the security features?**
A: Not recommended, but you can. They're already production-ready and don't hurt.

**Q: How much of this should I change?**
A: Change only the business logic (services, models, routes). Keep security/config unchanged.

**Q: Can I use different databases?**
A: Yes! The structure works with any database. Just change config and services.

**Q: Is this MIT licensed?**
A: See LICENSE file in the repo.

**Q: Can I use this commercially?**
A: Yes! Check the LICENSE file for terms.

---

## 🎓 What You'll Learn

By using this template, you'll understand:
- ✅ FastAPI best practices
- ✅ Production-ready security
- ✅ Configuration management
- ✅ Error handling patterns
- ✅ Logging strategies
- ✅ API endpoint design
- ✅ Middleware usage
- ✅ Startup/shutdown events

---

## 📞 Getting Help

- **Issues with template**: Check QUICKSTART.md
- **Security questions**: See SECURITY.md
- **Deployment questions**: See DEPLOYMENT.md
- **Report bugs**: GitHub Issues

---

**Status**: ✅ Ready to Use as Template  
**Version**: 1.0.0  
**Last Updated**: March 2026

Happy coding! 🚀
