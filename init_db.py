from database import engine
from models import Base

# This will create the tables in the database
Base.metadata.create_all(bind=engine)
print("Database initialized.")
