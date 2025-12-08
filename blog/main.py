from fastapi import FastAPI, Depends, Response,status, HTTPException
from passlib.context import CryptContext
from blog import schemas
from blog.schemas import Blog, ShowBlog,User
from blog import model
from blog.database import engine,SessionLocal
from sqlalchemy.orm import Session


app = FastAPI() 




model.Base.metadata.create_all(bind=engine)  # Create the database tables   

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/create",status_code=status.HTTP_201_CREATED)
def create_item(blog: Blog, db: Session=Depends(get_db)):
    new_blog = model.Blog(title=blog.title, body=blog.body)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)    
    return new_blog

@app.get("/blog",response_model=list[ShowBlog])#list of showblog
def all(db: Session=Depends(get_db)):
    blogs = db.query(model.Blog).all()
    return blogs


@app.get("/blog/{id}",status_code=status.HTTP_200_OK, response_model=ShowBlog)#map from blog to showblog
def get_by_id(id:int, response: Response ,db: Session=Depends(get_db) ):
    blog=db.query(model.Blog).filter(model.Blog.id==id).first()
    if blog is None:
        #response.status_code=status.HTTP_404_NOT_FOUND
        #return {"detail": "blog was not found"}
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with the id {id} is not available")
    return blog


@app.delete("/delete/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_blog(id:int, db: Session=Depends(get_db)):
    blog=db.query(model.Blog).filter(model.Blog.id==id)
    if blog.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"blog with the id {id} is not available")
    blog.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/update/{id}",status_code=status.HTTP_202_ACCEPTED)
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


#############################################


pwd_cxt = CryptContext(schemes=["bcrypt"], deprecated="auto")



@app.post("/user")
def create_user(request: schemas.User, db: Session=Depends(get_db)):   
    hashed_password = pwd_cxt.hash(request.password)
    new_user = model.User(name=request.name, email=request.email, password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)    
    return new_user


@app.delete("/user/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id:int, db: Session=Depends(get_db)):
    user=db.query(model.User).filter(model.User.id==id)
    if user.first() is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"user with the id {id} is not available")
    user.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)