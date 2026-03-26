# PNBLABS Task Manager

## Instalar
Crie e ative o ambiente virtual:

Windows:
```bat
python -m venv venv
venv\Scripts\activate
```

Depois instale:
```bat
pip install -r requirements.txt
```

## Configurar o banco PostgreSQL
Por padrão este projeto usa **SQLite** para você conseguir rodar sem precisar de PostgreSQL.

Se você quiser usar PostgreSQL, ajuste o arquivo `.env` com a sua `DATABASE_URL` e (no pgAdmin) crie o banco:
```sql
CREATE DATABASE pnblabs_tasks;
```

Exemplo de `.env` para PostgreSQL:
```env
DATABASE_URL=postgresql://postgres:1234@localhost/pnblabs_tasks
```

## Rodar
```bat
uvicorn app.main:app --reload
```

Abra:
- http://127.0.0.1:8000/docs (Swagger)

## Criar 20 tarefas (TI)
Com o banco configurado e as dependências instaladas, rode:

```bat
python seed_tasks.py
```

## Exportar Excel
Abra no navegador (ou via Swagger):
- `GET /export/ti`

