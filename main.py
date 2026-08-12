from fastapi import FastAPI
from database import Base, engine
from routers import book_router

app = FastAPI()

Base.metadata.create_all(bind= engine)

app.include_router(book_router.router)

@app.get("/")
def root():
    return {
        "message" : "API is running"
    }