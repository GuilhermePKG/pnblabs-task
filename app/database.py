from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    # Fallback para facilitar testes sem precisar instalar/rodar PostgreSQL.
    # O arquivo será criado na pasta do projeto (pnblabs-task).
    DATABASE_URL = "sqlite:///./pnblabs_tasks.db"

engine = create_engine(DATABASE_URL)

# Evita auto-commit e auto-flush inesperado em testes/aulas.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

