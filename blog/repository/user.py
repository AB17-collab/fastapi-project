from sqlalchemy.orm import Session
from blog.hashing import Hash
from blog.routers import blog
from .. import database
from fastapi import Depends, HTTPException, status
from .. import models, schemas

def get_all(db: Session = Depends(database.get_db)):
    users = db.query(models.User).all()
    return users

def create_user(request: schemas.User, db: Session = Depends(database.get_db)):
    new_user = models.User(name=request.name, email=request.email, age=request.age, password=Hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_user(id: int, db: Session = Depends(database.get_db)):
    user = db.query(models.User).filter(models.User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {id} not found")
    return user