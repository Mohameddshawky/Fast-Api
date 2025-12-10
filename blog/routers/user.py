from fastapi import APIRouter,status,HTTPException,Response
from fastapi import Depends
from blog import schemas
from sqlalchemy.orm import Session
from blog import model
from blog.database import get_db


router = APIRouter()

@router.post("/user",response_model=schemas.ShowUser, status_code=status.HTTP_201_CREATED,tags=["Users"])
def create_user(request: schemas.User, db: Session=Depends(get_db)):   
    new_user = model.User(name=request.name, email=request.email, password=request.password)#hashing.hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)    
    return new_user


@router.delete("/user/{id}",status_code=status.HTTP_204_NO_CONTENT,tags=["Users"])
def delete_user(id:int, db: Session=Depends(get_db)):
    user=db.query(model.User).filter(model.User.id==id)
    if user.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with the id {id} is not available")
    user.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/user/{id}",status_code=status.HTTP_200_OK, response_model=schemas.ShowUser,tags=["Users"])#map from blog to showblog
def Get_user(id:int,db: Session=Depends(get_db) ):
    user=db.query(model.User).filter(model.User.id==id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with the id {id} is not available")
    return user