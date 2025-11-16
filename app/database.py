from sqlalchemy import create_engine
from config import SQLALCHEMY_DATABASE_URL

# Create MySQL engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

def get_connection():
    return engine.connect()
