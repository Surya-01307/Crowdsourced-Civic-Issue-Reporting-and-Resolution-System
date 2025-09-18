from sqlalchemy import create_engine, MetaData
from sqlalchemy.orm import sessionmaker

# change username/password if needed
POSTGRES_URI = "postgresql://postgres:@localhost:5432/civic_app"

engine = create_engine(POSTGRES_URI)
SessionLocal = sessionmaker(bind=engine)
metadata = MetaData()
