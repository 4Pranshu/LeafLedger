"""
One-time script to embed all plant records into pgvector.
Run after seeding data:

    uv run python scripts/embed_plants.py
"""

import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlmodel import Session
from database import engine, create_db_and_tables
from services.rag_service import embed_all_plants


def main():
    create_db_and_tables()

    with Session(engine) as session:
        print("Embedding all plant records...")
        count = embed_all_plants(session)
        print(f"Successfully embedded {count} plants into pgvector.")


if __name__ == "__main__":
    main()
