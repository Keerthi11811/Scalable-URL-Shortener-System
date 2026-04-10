from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# 1. Database Configuration
SQLALCHEMY_DATABASE_URL = "sqlite:///./shortener.db"

# 2. Create the Engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# 3. Session Factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base class for our classes to inherit from
Base = declarative_base()

# 5. THE CRITICAL PART: The Model Class
class URLModel(Base):
    __tablename__ = "links"
    
    id = Column(Integer, primary_key=True, index=True)
    long_url = Column(String)
    short_code = Column(String, unique=True, index=True)

# 6. Create the table in the database
Base.metadata.create_all(bind=engine)