from fastapi import APIRouter,Depends,HTTPException,status
from blog import schemas
from sqlalchemy.orm import Session
from blog.database import get_db
from .. import model
router=APIRouter(
    tags=["/Authentication"]
    )


@router.post('/login')
def login(request:schemas.login,db: Session=Depends(get_db)):
    user=db.query(model.User).filter(model.User.email==request.username).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND
                            ,detail="invalid login")
    return user