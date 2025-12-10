from sqlalchemy.orm import Session
from .. import model
from fastapi import status,HTTPException,Response



def create(request:model.User,db:Session):
    new_user = model.User(name=request.name, email=request.email, password=request.password)#hashing.hash.bcrypt(request.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)    
    return new_user


def delete(id:int,db:Session):
    user=db.query(model.User).filter(model.User.id==id)
    if user.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with the id {id} is not available")
    user.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


def get(id:int,db:Session):
    user=db.query(model.User).filter(model.User.id==id).first()
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with the id {id} is not available")
    return user

