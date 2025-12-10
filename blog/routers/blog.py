from fastapi import APIRouter
from fastapi import Depends
from blog.schemas import  ShowBlog
from sqlalchemy.orm import Session
from blog import model
from blog.main import get_db




router = APIRouter()


@router.get("/blog",response_model=list[ShowBlog],tags=["blogs"])#list of showblog
def all(db: Session=Depends(get_db)):
    blogs = db.query(model.Blog).all()
    return blogs
  