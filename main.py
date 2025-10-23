from typing import Union

from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.ext.declarative import declarative_base

app = FastAPI()


DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True, auto_increment=True)
    title = Column(String, index=True)
    description = Column(String, index=True)


Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class TodoCreate(BaseModel):
    title: str
    description: str


class Item(BaseModel):
    name: str
    price: float
    is_offer: bool = None


class AddNum(BaseModel):
    num_one: int
    num_two: int


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.post("/add")
def add_two_num(data: AddNum):
    return {"result": data.num_one + data.num_two}


@app.get("/todo")
def get_todos(db: Session = Depends(get_db)):
    todos = db.query(Todo).all()
    return todos


@app.get("/todo/{todo_id}")
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    return todo


@app.post("/todo")
def add_todo(data: TodoCreate, db: Session = Depends(get_db)):
    todo = Todo(title=data.title, description=data.description)
    db.add(todo)
    db.commit()
    return {"message": "Todo has been created"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
