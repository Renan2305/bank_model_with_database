from fastapi import FastAPI, HTTPException, Depends
from schemas import USERS, USERSCreate,BANK, BANKCreate
from passlib.context import CryptContext
from security import hash_password 
from database import SessionLocal, engine, Base
from sqlalchemy.orm import Session

import schemas
import crud
import models

# Create database tables
Base.metadata.create_all(bind= engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db 
    finally:
        db.close()



@app.get('/')
async def root():
    return {'Hebrews 11:1':' Now faith is the substance of things hoped for, the evidence of things not seen.'}


# users registration
@app.post('/users-registration')
async def users_registration(user_data: schemas.USERSCreate, db: Session = Depends(get_db)):
         # Check if user already exists
        existing_user = crud.get_user_by_email(db,user_data.email)
        if existing_user.email == user_data.email: 
            raise HTTPException(status_code= 400, detail= 'Email already registered.')
        

         # Create the user in the DB
        user = crud.create_user(db, user_data)
        return {'Message': f'The user {user.name} has been registered successfully.'}

        

# add bank info
@app.post('/add-bank-inf')
def bank_inf(bank_data: schemas.BANKCreate, db: Session = Depends(get_db)):
    # Check for existing similar bank record
    existing_banks = crud.get_all_banks(db)
    for b in existing_banks:
        if b.name == bank_data.name and b.date_birth == bank_data.date_birth and b.email == bank_data.email:
            raise HTTPException(status_code=400, detail='Bank info already exists.')

    bank = crud.create_bank(db, bank_data)
    return {'Message': f'The user {bank.name} has been added successfully.'}

# get All Banks
@app.get('/bank-list')
def bank_list(db: Session = Depends(get_db)):
    banks = crud.get_all_banks(db)
    return {'Bank information': banks}



# update bank-inf
@app.put('/update-bank-inf')
def update_bank(bank_id: str, updated_data: schemas.BANKCreate, db: Session = Depends(get_db)):
    bank = crud.get_bank_by_id(db, bank_id)
    if not bank:
        raise HTTPException(status_code=404, detail='Bank details not found.')

    # Update fields manually
    for key, value in updated_data.dict().items():
        setattr(bank, key, value)

    db.commit()
    db.refresh(bank)
    return {'Message': f'The bank information for {bank.name} has been updated successfully.'}

# delete bank inf
@app.delete('/delete-bank-inf')
def delete_bank_inf(bank_id: str, db: Session = Depends(get_db)):
    bank = crud.get_bank_by_id(db, bank_id)
    if not bank:
        raise HTTPException(status_code=404, detail='Bank details do not exist.')

    db.delete(bank)
    db.commit()
    return {'Message': f'The information for {bank.name} has been deleted successfully.'}