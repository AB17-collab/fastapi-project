from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from .. import schemas, database as db, models, token
from ..hashing import Hash
from ..schemas import Token
from sqlalchemy.orm import Session

router = APIRouter(
    tags=["Authentication"]
)


@router.post("/login", response_model=Token)
def login(request: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(db.get_db)):

    user = db.query(models.User).filter(
        models.User.name == request.username
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not Hash.verify(request.password, user.password):
        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )

    access_token = token.create_access_token(
        data={"sub": user.name}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }