from sqlalchemy import Column, String, Date, Float
from sqlalchemy.ext.declarative import declarative_base
import uuid

Base = declarative_base ()

class Bank(Base):
    __tablename__ = 'banks'

    bank_id = Column(String, primary_key = True, default= lambda: str(uuid.uuid4()))
    name = Column(String)
    date_birth = Column(Date)
    email = Column(String, unique = True)
    address = Column (String)
    post_code = Column(String)
    job_title = Column(String)
    employment_status = Column(String)
    salary = Column(Float)

class User(Base):
    __tablename__ = 'users'

    users_id = Column(String, primary_key = True, default= lambda: str(uuid.uuid4()))
    name = Column(String)
    email = Column(String, unique = True)
    date_birth = Column(String)
    password = Column(String)

