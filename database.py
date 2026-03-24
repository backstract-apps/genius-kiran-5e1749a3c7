

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-734c42fde1624199926c59b885ac806e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQzMzA2NTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQxZTU5LTAxMDEtNzljMy1hZWIxLTI2NzdkYzA3YWViMyJdfSwicnciOnsibnMiOlsiMDE5ZDFlNTktMDEwMS03OWMzLWFlYjEtMjY3N2RjMDdhZWIzIl19fSwicmlkIjoiN2ExNDZjYzMtNjQ2NS00NTZmLTkzZDQtODhmZmNiNzcxOGIwIn0.qCWW7t-UWnjd1EEUsRIyFe1zyY7YiWGfVAhZ_A4Si4soOA2zTEBH7M9il-LSPOw50LvjvBYSrHNnePDMKZ3KDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

