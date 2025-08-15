from fastapi import FastAPI
from database import Base, engine
from routers import auth, book

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Book Library API")

app.include_router(auth.router, prefix="/auth")
app.include_router(book.router)
