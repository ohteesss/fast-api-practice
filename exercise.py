from typing import Union
from datetime import date
from dummy_data import dummy_books, dummy_users, dummy_borrow_logs

from fastapi import FastAPI, Depends, Query
from pydantic import BaseModel
from sqlalchemy import (
    Column,
    Integer,
    String,
    create_engine,
    Boolean,
    Date,
    ForeignKey,
    func,
)
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base


app = FastAPI()


DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, auto_increment=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    published_year = Column(Integer, nullable=False)
    available = Column(Boolean, default=True)


class Member(Base):
    __tablename__ = "members"
    id = Column(Integer, primary_key=True, auto_increment=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    joined_date = Column(Date, nullable=False)


class Borrowed_Books(Base):
    __tablename__ = "borrowed_books"
    id = Column(Integer, primary_key=True, auto_increment=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False)
    member_id = Column(Integer, ForeignKey("members.id"), nullable=False)
    borrow_date = Column(Date, nullable=False)
    return_date = Column(Date, nullable=True)


Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class CreateBook(BaseModel):
    title: str
    author: str
    published_year: str


class CreateMember(BaseModel):
    full_name: str
    email: str


class CreateBorrowedBook(BaseModel):
    book_id: str
    member_id: str


@app.post("/member")
def create_member(data: CreateMember, db: Session = Depends(get_db)):
    member = Member(
        full_name=data.full_name, email=data.email, joined_date=date.today()
    )
    db.add(member)
    db.commit()
    return member


@app.post("/borrowed_books/{book_id}/{member_id}")
def create_borrowed_book(book_id: str, member_id: str, db: Session = Depends(get_db)):
    borrowed_book = Borrowed_Books(
        book_id=book_id,
        member_id=member_id,
        borrow_date=date.today(),
    )
    db.add(borrowed_book)
    db.commit()
    return borrowed_book


# @app.get("/books")
# def get_books(isAvailable: bool = Query(...), db: Session = Depends(get_db)):
#     books = db.query(Book).filter(Book.available == isAvailable).all()
#     return books


@app.get("/books")
def get_books(db: Session = Depends(get_db)):
    books = db.query(Book).all()
    return books


@app.get("/books/available")
def get_available_books(db: Session = Depends(get_db)):
    books = db.query(Book).filter(Book.available == True).all()
    return books


@app.get("/members/at-least-two-books")
def get_members_with_at_least_two_books(db: Session = Depends(get_db)):
    members = (
        db.query(Member)
        .join(Borrowed_Books)
        .group_by(Member.id)
        .having(func.count(Borrowed_Books.id) >= 2)
        .all()
    )
    return members


@app.get("/borrowed-books")
def get_borrowed_books(
    book_id: Union[int, None] = Query(None),
    member_id: Union[int, None] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(Borrowed_Books)
    if book_id:
        query = query.filter(Borrowed_Books.book_id == book_id)
    if member_id:
        query = query.filter(Borrowed_Books.member_id == member_id)
    borrowed_books = query.all()
    return borrowed_books


@app.get("/borrowed-books/most-frequent")
def get_most_frequent_borrowed_books(db: Session = Depends(get_db)):
    borrowed_books = (
        db.query(Borrowed_Books.book_id, func.count(Borrowed_Books.id).label("count"))
        .group_by(Borrowed_Books.book_id)
        .order_by(func.count(Borrowed_Books.id).desc())
        .all()
    )
    return borrowed_books


@app.delete("/book/published-year-less-than/{year}")
def delete_books_published_before(year: int, db: Session = Depends(get_db)):
    db.query(Book).filter(Book.published_year < year).delete()
    db.commit()
    return {"message": f"Books published before {year} have been deleted."}


@app.delete("/member/{member_id}")
def delete_member(member_id: int, db: Session = Depends(get_db)):
    db.query(Member).filter(Member.id == member_id).delete()
    db.query(Borrowed_Books).filter(Borrowed_Books.member_id == member_id).delete()
    db.commit()
    return {"message": f"Member with ID {member_id} has been deleted."}


@app.post("/books")
def post_array_books(db: Session = Depends(get_db)):
    for book in dummy_books:
        db.add(Book(**book))
    db.commit()
    return {"message": "Books have been added"}


@app.post("/members")
def post_members(db: Session = Depends(get_db)):
    for member in dummy_users:
        db.add(Member(**member))
    db.commit()
    return {"message": "Members have been added succesfully"}


@app.post("/borrowed-books")
def post_borrowed_books(db: Session = Depends(get_db)):
    for borrowed_books in dummy_borrow_logs:
        # make the book unavailable
        book = db.query(Book).filter(Book.id == borrowed_books["book_id"]).first()
        if book:
            book.available = False
        db.add(Borrowed_Books(**borrowed_books))
    db.commit()
    return {"message": "Borrowed books have been added successfully"}


@app.delete("/borrowed-books")
def delete_borrowed_books(db: Session = Depends(get_db)):
    db.query(Borrowed_Books).delete()
    db.commit()
    return {"message": "All borrowed books have been deleted."}
