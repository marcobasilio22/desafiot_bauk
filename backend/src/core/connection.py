import os
from urllib.parse import quote_plus
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session
from typing import Generator
from constants import DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME

db_user = os.getenv('DB_USER', DB_USER)
db_password = os.getenv('DB_PASSWORD', DB_PASSWORD)
db_host = os.getenv('DB_HOST', DB_HOST)
db_port = os.getenv('DB_PORT', DB_PORT)
db_name = os.getenv('DB_NAME', DB_NAME)

if not all([db_user, db_password, db_host, db_port, db_name]):
    raise ValueError("Missing database configuration variables.")

db_password_encoded = quote_plus(str(db_password))

db_url = f"postgresql://{db_user}:{db_password_encoded}@{db_host}:{db_port}/{db_name}"

engine = create_engine(db_url, echo=False)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

def get_session() -> Generator[Session, None, None]:
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

def close_connection(session):
    session.close()
    print("Database connection closed.")
