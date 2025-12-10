from fastapi import APIRouter,status,HTTPException,Response
from fastapi import Depends
from blog.schemas import  ShowBlog,Blog
from sqlalchemy.orm import Session
from blog import model
from blog.database import get_db




router = APIRouter()


@router.get("/blog",response_model=list[ShowBlog],tags=["blogs"])#list of showblog
def all(db: Session=Depends(get_db)):
    blogs = db.query(model.Blog).all()
    return blogs


@router.post("/create",status_code=status.HTTP_201_CREATED,tags=["blogs"])
def create_item(blog: Blog, db: Session=Depends(get_db)):
    new_blog = model.Blog(title=blog.title, body=blog.body,user_id=1)#temporary user_id
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)    
    return new_blog


@router.get("/blog/{id}",status_code=status.HTTP_200_OK, response_model=ShowBlog,tags=["blogs"])#map from blog to showblog
def get_by_id(id:int, response: Response ,db: Session=Depends(get_db) ):
    blog=db.query(model.Blog).filter(model.Blog.id==id).first()
    if blog is None:
        #response.status_code=status.HTTP_404_NOT_FOUND
        #return {"detail": "blog was not found"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with the id {id} is not available")
    return blog


@router.delete("/delete/{id}",status_code=status.HTTP_204_NO_CONTENT,tags=["blogs"])
def delete_blog(id:int, db: Session=Depends(get_db)):
    blog=db.query(model.Blog).filter(model.Blog.id==id)
    if blog.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with the id {id} is not available")
    blog.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/update/{id}",status_code=status.HTTP_202_ACCEPTED,tags=["blogs"])
def update_blog(id:int, updated_blog: Blog, db: Session=Depends(get_db)):
    blog_query=db.query(model.Blog).filter(model.Blog.id==id)
    blog=blog_query.first()
    if blog is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with the id {id} is not available")
    blog_query.update({
    "title": updated_blog.title,
    "body": updated_blog.body
    }, synchronize_session=False)
    db.commit()
    # optional, reload from DB
    return blog_query.first()

