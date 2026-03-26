from .models import Task


def task_to_dict(task: Task) -> dict:
    # Serializa manualmente para garantir que FastAPI consiga retornar JSON.
    return {
        "id": task.id,
        "titulo": task.titulo,
        "descricao": task.descricao,
        "usuario": task.usuario,
        "setor": task.setor,
    }


def create_task(db, task):
    payload = task.model_dump() if hasattr(task, "model_dump") else task.dict()
    new = Task(**payload)
    db.add(new)
    db.commit()
    db.refresh(new)
    return new


def get_tasks(db):
    return db.query(Task).all()

