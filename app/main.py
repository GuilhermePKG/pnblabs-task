from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import pandas as pd

from .database import Base, engine, SessionLocal
from .models import Task
from . import schemas, crud

app = FastAPI()

_TABLES_CREATED = False


def ensure_tables():
    """Garante que as tabelas existam quando o Postgres estiver disponível."""
    global _TABLES_CREATED
    if _TABLES_CREATED:
        return
    try:
        Base.metadata.create_all(bind=engine)
        _TABLES_CREATED = True
    except Exception:
        # Se o Postgres ainda não estiver rodando, não impede o servidor de subir.
        # A primeira requisição que exigir DB vai tentar novamente.
        return


def get_db():
    ensure_tables()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/tasks")
def create(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    new_task = crud.create_task(db, task)
    return crud.task_to_dict(new_task)


@app.get("/tasks")
def list_tasks(db: Session = Depends(get_db)):
    tasks = crud.get_tasks(db)
    return [crud.task_to_dict(t) for t in tasks]


@app.get("/export/ti")
def export(db: Session = Depends(get_db)):
    tasks = db.query(Task).filter(Task.setor == "TI").all()

    # Mantém o formato pedido no enunciado, mas removendo metadados internos do SQLAlchemy.
    data = []
    for t in tasks:
        d = t.__dict__.copy()
        d.pop("_sa_instance_state", None)
        data.append(d)

    df = pd.DataFrame(data)
    df.to_excel("tarefas_ti.xlsx")

    return {"msg": "Excel criado"}

