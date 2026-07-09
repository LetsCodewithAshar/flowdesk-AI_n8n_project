from sqlalchemy import create_engine          # Creates database connection
from sqlalchemy.orm import sessionmaker       # Creates database sessions
from sqlalchemy.orm import declarative_base   # Base class for ORM models

import os                                     # Access environment variables
from dotenv import load_dotenv                # Loads variables from .env file
from urllib.parse import quote_plus           # Encodes special characters in URLs/passwords

load_dotenv()

password = os.getenv("DATABASE_PASSWORD")

if password is None:
    raise ValueError("DATABASE_PASSWORD is not set in .env")

password = quote_plus(password)

Base = declarative_base()

DATABASE_URL = f"mysql+pymysql://root:{password}@localhost:3306/flowdesk_ai"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)