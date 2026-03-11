

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-8fbc235cac0949808474bde6e7b976b6-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzMyMTM4NDIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNkYmM3LWU0MDEtNzUzOS05YTRjLTk1MGFhMTc2ZmVkOSJdfSwicnciOnsibnMiOlsiMDE5Y2RiYzctZTQwMS03NTM5LTlhNGMtOTUwYWExNzZmZWQ5Il19fSwicmlkIjoiODVmNWI4YmItODA4Ni00NjY4LTkzNTItYTlmMzliOTRjMmU0In0.HiUqKyyZvZeiNCMomlglsgp3HqSN1ySNXfWxS9KtRvMV02FtQrQprpvLr_YETupnESN65ynVCCdOJN1A3sFHAg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

