from fastapi import APIRouter,Depends,HTTPException,status
from blog import schemas
from sqlalchemy.orm import Session
from blog.database import get_db
from .. import model
from datetime import timedelta 
from fastapi.security import OAuth2PasswordRequestForm
from blog.JWTtoken import create_access_token
router=APIRouter(
    tags=["/Authentication"]
    )


@router.post('/login')
def login(request:OAuth2PasswordRequestForm=Depends(),db: Session=Depends(get_db)):
    user=db.query(model.User).filter(model.User.email==request.username and model.User.password==request.password).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND
                            ,detail="invalid login")
    access_token=create_access_token(
        data={"sub":user.email}
    )
    return {"access_token":access_token,"token_type":"bearer"}

