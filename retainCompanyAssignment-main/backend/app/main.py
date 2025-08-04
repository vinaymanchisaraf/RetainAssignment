from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from . import models, schemas
from .database import SessionLocal, engine

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database setup
models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/shorten")
async def shorten_url(url: schemas.URLBase, db: Session = Depends(get_db)):
    # Implementation here
    pass

@app.get("/{short_code}")
async def redirect_url(short_code: str, db: Session = Depends(get_db)):
    # Implementation here
    pass