from app.database import SessionLocal, engine, Base  # noqa: F401
from app.models import Task


def main():
    # Garante que a tabela exista (evita erro caso o Postgres esteja vazio).
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        # Se já houver tarefas, não duplicar (ajuda no requisito de testes).
        if db.query(Task).count() > 0:
            print("Já existem tarefas no banco. Nada a fazer.")
            return

        for i in range(1, 21):
            db.add(
                Task(
                    titulo="Ajustar API",
                    descricao="Corrigir bug",
                    usuario="Guilherme",
                    setor="TI",
                )
            )
        db.commit()
        print("Inseridas 20 tarefas com setor 'TI'.")
    finally:
        db.close()


if __name__ == "__main__":
    main()

