from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, validator
from datetime import date
import uuid
import re

# Bank information to register
class BANKCreate(BaseModel):
    name: str
    date_birth: date
    email: EmailStr
    address:str
    post_code:str
    job_title: str
    employment_duration: float
    salary: float

# Generate automatic bank_id
class BANK(BANKCreate):
    bank_id: str = Field(default_factory = lambda: str(uuid.uuid4()))


# Create an user
class USERSCreate(BaseModel):
    name: str
    email: EmailStr
    date_birth: date
    password: str


# Generate automaict user_id
class USERS(USERSCreate):
    users_id: str = Field(default_factory = lambda: str(uuid.uuid4()))

@validator('password')
def validator_password(cls,value):
    if len(value) < 8:
        raise ValueError('Password must be at least 8 characters long.')
    if not re.search('r/d', value):
        raise ValueError('Password must contain at least one digit.')
    return value 