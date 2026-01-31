from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas , crud

app = FastAPI()

# This is the "Dependency" that provides a DB session to your routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/tasks", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
   return crud.create_task(db=db, task=task)

@app.get("/tasks/{task_id}", response_model=schemas.Task)
def get_tasks(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        return HTTPException(status_code=404, detail="Task not found")
    return task

@app.get("/tasks", response_model=list[schemas.Task])
def list_tasks(db: Session = Depends(get_db), status: str = None, skip:int = 0, limit:int = 100):
    return crud.get_tasks(db, status=status, skip=skip, limit=limit)

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int, db: Session = Depends(get_db)):
    success = crud.delete_task(db, task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}


