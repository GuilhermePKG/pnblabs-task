from pydantic import BaseModel


class TaskCreate(BaseModel):
    titulo: str
    descricao: str
    usuario: str
    setor: str

