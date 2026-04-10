from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette.responses import RedirectResponse
from .utils import encode_base62
from .database import SessionLocal, URLModel, engine, Base

# Ensure tables are created
Base.metadata.create_all(bind=engine)

# CRITICAL: This variable name must match the 'app' in 'uvicorn app.main:app'
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to Keerthi's Scalable URL Shortener API. Go to /docs to test!"}

@app.post("/shorten")
def shorten_url(long_url: str, db: Session = Depends(get_db)):
    new_url = URLModel(long_url=long_url)
    db.add(new_url)
    db.commit()
    db.refresh(new_url)
    
    short_code = encode_base62(new_url.id)
    new_url.short_code = short_code
    db.commit()

    return {"short_url": f"http://127.0.0.1:8000/{short_code}"}

@app.get("/{short_code}")
def redirect_to_url(short_code: str, db: Session = Depends(get_db)):
    link = db.query(URLModel).filter(URLModel.short_code == short_code).first()
    if not link:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(url=link.long_url)