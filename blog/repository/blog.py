from sqlalchemy.orm import Session
from .. import model
from fastapi import status,HTTPException,Response

def get_all(db:Session):
    blogs = db.query(model.Blog).all()
    return blogs

def get_byId(id:int,db:Session):
    blog=db.query(model.Blog).filter(model.Blog.id==id).first()
    if blog is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with the id {id} is not available")
    return blog


def create(db:Session,blog:model.Blog):
    new_blog = model.Blog(title=blog.title, body=blog.body,user_id=1)#temporary user_id
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)    
    return new_blog


def delete(id:int,db:Session):
    blog=db.query(model.Blog).filter(model.Blog.id==id)
    if blog.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with the id {id} is not available")
    blog.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

def update(id:int ,updated_blog:model.Blog,db:Session):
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

