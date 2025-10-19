import os
import sys
from pathlib import Path

# Add the project root directory to Python path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from sqlalchemy import create_engine
from sqlalchemy_utils import database_exists, create_database
from db.postgres import Base
from config.settings import settings

def init_db():
    engine = create_engine(settings.DATABASE_URL)
    
    if not database_exists(engine.url):
        create_database(engine.url)
        print(f"Created database at {settings.DATABASE_URL}")
    
    Base.metadata.create_all(bind=engine)
    print("Created all database tables")

if __name__ == "__main__":
    init_db()