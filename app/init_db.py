from database import Base, engine
from models import Task



print("Creating table in PostgreSQL")

Base.metadata.create_all(bind=engine)

print("Successfully created")