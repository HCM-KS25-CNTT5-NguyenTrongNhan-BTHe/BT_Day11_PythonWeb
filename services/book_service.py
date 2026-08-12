from models.book_model import Book
from sqlalchemy.orm import Session
from typing import Optional
from schemas import book_schema


def get_books(db: Session):
    return db.query(Book).all()


def get_book_by_id(id: int, db: Session):
    return db.query(Book).filter(Book.id == id).first()


def filter_book(query_str: str, db: Session):
    return (
        db.query(Book)
        .filter(
            (Book.title.ilike(f"%{query_str}%"))
            | (Book.author.ilike(f"%{query_str}%"))
            | (Book.category.ilike(f"%{query_str}%"))
        ).all()
    )


def borrow_warning(db: Session, threshold: int = 5):
    return db.query(Book).filter(Book.available_quantity <= threshold).all()


def top_borrowed(db: Session, limit: int = 5):
    return db.query(Book).order_by(Book.borrow_count.desc()).limit(limit)


def create_book(book_in: book_schema.BookCreateSchema, db: Session):
    new_book = Book(**book_in.model_dump())

    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def update_book(book_id : int, book_in: book_schema.BookUpdateSchema, db: Session):
    found_book = get_book_by_id(book_id, db)

    if not found_book:
        return None

    update_data = book_in.model_dump(exclude_unset= True)
    for field, value in update_data.items():
        setattr(found_book, field, value)

    db.commit()
    db.refresh(found_book)
    return found_book

def delete_book(db: Session, book_id: int):
    delete_book = get_book_by_id(book_id, db)
    if not delete_book:
        return False
    db.delete(delete_book)
    db.commit()
    return True