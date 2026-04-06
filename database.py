

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d8b07aa671484b3abb65db02b8469b04-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU0NTgxNDIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2MThkLTIzMDEtNzcxMi04ZDUzLTZhMmU1ZTdmYmM5MSJdfSwicnciOnsibnMiOlsiMDE5ZDYxOGQtMjMwMS03NzEyLThkNTMtNmEyZTVlN2ZiYzkxIl19fSwicmlkIjoiZTkxY2I3Y2ItNmY3Ny00MzhlLWFiMzgtMjJiYjgzNzJmMzBjIn0.X0OocI7oAawv0nVzF8XJDzRPt_aS9tX9vgF2-D1wFCcUsJB1OB0kUDpvQ1iZ_IuRwSU-lz4igooeXlU1zycQBg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

