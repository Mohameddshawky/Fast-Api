from fastapi import FastAPI
from pydantic import BaseModel
from blog.schemas import Blog

app = FastAPI() 


    

@app.post("/create")
def create_item(blog: Blog):
    return {'title': blog.title, 'body': blog.body}