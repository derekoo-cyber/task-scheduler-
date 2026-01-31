from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base,sessionmaker

engine = create_engine("postgresql://postgres:1234@localhost/task_scheduler_db"
                       , echo=False)

Base=declarative_base()

SessionLocal= sessionmaker(autocommit=False, autoflush=False, bind=engine)
