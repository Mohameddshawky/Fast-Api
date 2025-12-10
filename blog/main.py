from fastapi import FastAPI
from blog import model
from blog.database import engine
from blog.routers import blog,user,authentication

app = FastAPI() 




model.Base.metadata.create_all(bind=engine)  # Create the database tables   



app.include_router(blog.router)
app.include_router(user.router)
app.include_router(authentication.router)












