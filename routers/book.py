from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal
import crud, schemas
from routers.auth import bearer_scheme, SECRET_KEY
from jose import jwt, JWTError

router = APIRouter(prefix="/books", tags=["Books"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(credentials = Depends(bearer_scheme)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return username
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@router.post("/", response_model=schemas.Book)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    return crud.create_book(db, book)

@router.get("/", response_model=List[schemas.Book])
def get_books(db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    return crud.get_books(db)

@router.get("/search", response_model=List[schemas.Book])
def search_books(keyword: str, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    return crud.search_books(db, keyword)

@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    success = crud.delete_book(db, book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"detail": "Book deleted successfully"}
