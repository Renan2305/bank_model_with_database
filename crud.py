from sqlalchemy.orm import Session
import models, schemas
from security import hash_password

#Create a new user in the database
def create_users(db: Session, user: schemas.USERSCreate):
    db_user = models.Users(
       name = user.name, 
       email = user.email, 
       date_birth = user.date_birth,
       password = hash_password(user.password)
    )


#add session, save in database, refresh database and return to saved user
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# Fetch a user by their ID
def get_user_by_id(db: Session, user_id: str ):
    return db.query(models.User). filter(models.User.users_id == user_id).first()

# Fetch a user by their email (useful for login)
def get_user_by_email(db: Session, email:str):
    return db.query(models.User).filter(models.User.email == email). first()

# Get a list of all users
def get_all_users(db: Session):
    db.query(models.User).all()

# Create a new bank record in the database
def create_bank(db: Session, bank: schemas.BANKCreate):
    db_bank = models.Bank(
        name = bank.name,
        date_birth = bank.date_birth,
        email = bank.email,
        address = bank.address,
        post_code = bank.post_code,
        job_title = bank.job_title,
        emplyement_status = bank.employment_duration, 
        salary = bank.salary,
    )
#add session, save in database, refresh database and return to saved bank data
    db.add(db_bank)
    db.commit()
    db.refresh(db_bank)
    return db_bank

# Get a bank record by its ID
def get_bank_by_id(db: Session, bank_id: str):
    return db.query(models.Bank).filter(models.Bank.bank_id == bank_id).first()

# Get all bank records
def get_all_banks(db: Session):
    return db.query(models.Bank).all()