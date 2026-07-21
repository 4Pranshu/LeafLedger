from sqlmodel import SQLModel, create_engine, Session, text

from config import settings

engine = create_engine(url=settings.DATABASE_URL, echo=settings.ECHO_SQL)


def create_db_and_tables():
    # Try to enable pgvector extension (required for RAG chatbot)
    try:
        with Session(engine) as session:
            session.exec(text("CREATE EXTENSION IF NOT EXISTS vector"))
            session.commit()
    except Exception as e:
        print(f"[WARNING] Could not create pgvector extension: {e}")
        print("[WARNING] RAG chatbot features will not work until pgvector is installed.")
        print("[WARNING] Install with: sudo apt-get install postgresql-16-pgvector")

    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
