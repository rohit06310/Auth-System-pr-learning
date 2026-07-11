from fastapi import FastAPI

app = FastAPI(
    title="Authentication API",
    description="Authentication system built with FastAPI",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Authentication API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }