from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:mugeni%40123@localhost:5432/product"
engine = create_engine(db_url)
session = sessionmaker(autocommit =False,autoflush= False,bind= engine )