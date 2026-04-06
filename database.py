

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5b83bb26fa344ee29bcaba721f2db806-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzU1MTAwODMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ2NGE1LWI2MDEtNzA3ZS1iMjlhLTZhMGMwNDNmMmY0YSJdfSwicnciOnsibnMiOlsiMDE5ZDY0YTUtYjYwMS03MDdlLWIyOWEtNmEwYzA0M2YyZjRhIl19fSwicmlkIjoiOGMwNzBkZWQtZTU1OC00YmJlLTg2MDctNTEzZjM0YWYxNTQzIn0.b1_Izhv2G10-93rhpoDZqF5b-mjJ5AwS8WNwDJ6Xlcn53wtCkV9E4ltVYz0jbBbigIxwjh_5g8JcSmbWUMkGBw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

