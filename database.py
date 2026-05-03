from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="mysql+mysqlconnector://root:root@localhost:3306/fastapi"
engine=create_engine(db_url)
session=sessionmaker(autocommit=False,autoflush=False,bind=engine)