from sqlalchemy import create_engine ,Column,Integer,String
from sqlalchemy.orm import sessionmaker,declarative_base,Session
from fastapi import FastAPI,Depends,HTTPException

app = FastAPI()
DATABASE_URL = 'sqlite:///./test_sqlalchemy_intrgration.db'

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

sessionLocal = sessionmaker(bind= engine)

Base = declarative_base()

class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer,primary_key=True,index=True)
    title = Column(String)
    compltete = Column(String)
Base.metadata.create_all(bind=engine)

def get_db():
    db = sessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/todos")
def create_todo(title:str,db:Session = Depends(get_db)):
    todo = Todo(title=title,compltete="False")
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return{
        "massage" : "Todo Created",
        "data" : todo
    }

#Read - Fetch Data 

# Read all data

@app.get("/todos")
def get_todos(db:Session = Depends(get_db)):
    todos = db.query(Todo).all()

    return{
        "Todo" : len(todos),
        "Data" : todos
    }

#Read id based data

@app.get("/todos/{todo_id}")
def get_todo(todo_id : int,db :Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
        raise HTTPException(
            status_code= 404 , 
            detail= "Todo not found"
        )
    return {
    "message": "Todo Created",
    "data": {
        "id": todo.id,
        "title": todo.title,
        "completed": todo.compltete
    }
}

#Upade data

@app.put("/todos/{todo_id}")

def update_todo(todo_id:int,title:str,db:Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if not todo:
            raise HTTPException(
                status_code= 404 , 
                detail= "Todo not found"
            )

    todo.title = title
    db.commit()
    db.refresh(todo)
    return{
        "message": "Todo Updated",
        "data" : todo
    }

# Delet data

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session =Depends(get_db)):
    pass