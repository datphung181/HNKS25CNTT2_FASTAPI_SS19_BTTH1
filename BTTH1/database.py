from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DB_URL = 'mysql+pymysql://root:tiennamz@localhost/supply_chain_db'

engine = create_engine(DB_URL)

Base = declarative_base()

LocalSession = sessionmaker(
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

def get_db():
    db = LocalSession()
    try:
        yield db
        
    finally:
        db.close()
        
        