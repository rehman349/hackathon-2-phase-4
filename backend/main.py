from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.auth.router import auth_router
from api.tasks.router import tasks_router
from api.chat.router import chat_router
from core.config import settings


app = FastAPI(
    title="Todo API",
    description="Backend API for the Todo application",
    version="1.0.0"
)

# Add CORS middleware to allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],  # Add your frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Include routers
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(tasks_router, prefix="/api/tasks", tags=["Tasks"])
app.include_router(chat_router, prefix="/api", tags=["Chat"])

@app.get("/")
def read_root():
    return {"message": "Todo API is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}