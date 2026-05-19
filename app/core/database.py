from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from app.core.config import settings
from dotenv import load_dotenv
engine=create_engine( 
    url=settings.DATABASE_URL,
    echo=settings.DEBUG,
    future=True
)
SessionLocal=sessionmaker(bind=engine,autocommit=False,autoflush=False)
Base=declarative_base()
def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()
