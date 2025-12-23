from fastapi import FastAPI
import uvicorn
from app.routes import router
from app.database import engine, Base
from app.models import User

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Authentication API")

app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "User Authentication API - Visit /docs for API documentation"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)