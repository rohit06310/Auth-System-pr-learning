from fastapi import FastAPI

from app.core.database import Base
from app.core.database import engine

# Import model so SQLAlchemy knows it exists
from app.models.user import User

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Authentication API",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "message": "Authentication API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }