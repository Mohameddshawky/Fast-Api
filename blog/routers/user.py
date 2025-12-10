from fastapi import APIRouter,status
from fastapi import Depends
from blog import schemas
from sqlalchemy.orm import Session
from blog.database import get_db
from..repository import user

router = APIRouter(
    prefix="/user",
    tags=["Users"]
)

@router.post("/",response_model=schemas.ShowUser, status_code=status.HTTP_201_CREATED)
def create_user(request: schemas.User, db: Session=Depends(get_db)):   
    return user.create(request,db)


@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id:int, db: Session=Depends(get_db)):
    return user.delete(id,db)



@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=schemas.ShowUser)#map from blog to showblog
def Get_user(id:int,db: Session=Depends(get_db) ):
    return user.get(id,db)
