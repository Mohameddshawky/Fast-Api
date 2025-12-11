from fastapi import APIRouter,status,Response
from fastapi import Depends
from blog import schemas
from blog.oauth2 import get_current_user
from blog.schemas import  ShowBlog,Blog
from sqlalchemy.orm import Session
from blog.database import get_db
from ..repository import blog



router = APIRouter(
    prefix="/blog",
    tags=["blogs"]
    )


@router.get("/",response_model=list[ShowBlog])#list of showblog
def all(db: Session=Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    return blog.get_all(db)


@router.post("/create",status_code=status.HTTP_201_CREATED)
def create_item(blog2: Blog, db: Session=Depends(get_db)):
    return blog.create(db,blog2)


@router.get("/{id}",status_code=status.HTTP_200_OK, response_model=ShowBlog)#map from blog to showblog
def get_by_id(id:int, response: Response ,db: Session=Depends(get_db) ):
    return blog.get_byId(id,db)



@router.delete("/delete/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(id:int, db: Session=Depends(get_db)):
    return blog.delete(id,db)


@router.put("/update/{id}",status_code=status.HTTP_202_ACCEPTED)
def update_blog(id:int, updated_blog: Blog, db: Session=Depends(get_db)):
    return blog.update(id,updated_blog,db)


