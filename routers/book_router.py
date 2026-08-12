from fastapi import APIRouter, status, HTTPException, Depends, Query
from services import book_service
from schemas import book_schema
from sqlalchemy.orm import Session
from database import get_db
from typing import List, Optional

router = APIRouter(prefix=f"/api/v1/books", tags=["Books"])


@router.get(
    "",
    response_model=List[book_schema.BookResponseSchema],
    status_code=status.HTTP_200_OK,
)
def get_books(db: Session = Depends(get_db)):
    db_book = book_service.get_books(db)

    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sách trong database!",
        )

    return db_book


@router.get(
    "/search",
    response_model=List[book_schema.BookResponseSchema],
    status_code=status.HTTP_200_OK,
)
def filter_book(
    query_str: str = Query(..., min_length=1), db: Session = Depends(get_db)
):
    db_book = book_service.filter_book(query_str, db)

    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sách trong database!",
        )

    return db_book


@router.get(
    "/borrow-warning",
    response_model=List[book_schema.BookResponseSchema],
    status_code=status.HTTP_200_OK,
)
def get_borrow_warning(threshold: int = Query(5, ge=1), db: Session = Depends(get_db)):
    db_book = book_service.borrow_warning(db, threshold)

    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sách trong database!",
        )

    return db_book


@router.get(
    "/top-borrowed",
    response_model=List[book_schema.BookResponseSchema],
    status_code=status.HTTP_200_OK,
)
def get_top_borrowed(limit: int = Query(5, ge=1), db: Session = Depends(get_db)):
    db_book = book_service.top_borrowed(db, limit)

    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sách trong database!",
        )

    return db_book


@router.post(
    "",
    response_model=book_schema.BookResponseSchema,
    status_code=status.HTTP_201_CREATED,
)
def create_book(book_in: book_schema.BookCreateSchema, db: Session = Depends(get_db)):
    return book_service.create_book(book_in, db)


@router.put(
    "/{book_id}",
    response_model=book_schema.BookResponseSchema,
    status_code=status.HTTP_200_OK,
)
def update_book(
    book_id: int, book_in: book_schema.BookUpdateSchema, db: Session = Depends(get_db)
):
    db_book = book_service.update_book(book_id, book_in, db)

    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sách trong database!",
        )

    return db_book


@router.delete(
    "/{book_id}",
    status_code=status.HTTP_200_OK,
)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    success = book_service.delete_book(db, book_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Sách không tồn tại"
        )
    return {"message": f"Đã xóa thành công Sách ID {book_id}"}


@router.get(
    "/{book_id}",
    response_model=book_schema.BookResponseSchema,
    status_code=status.HTTP_200_OK,
)
def get_a_book(book_id: int, db: Session = Depends(get_db)):
    db_book = book_service.get_book_by_id(book_id, db)

    if not db_book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sách trong database!",
        )

    return db_book
