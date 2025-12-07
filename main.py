from typing import Optional
from fastapi import FastAPI 
from pydantic import BaseModel


app = FastAPI() #

@app.get("/") 
def index():
    return "hello world"

@app.get("/user/{item_id}/{id2}")
def get_item(item_id: int, id2: int):
    return "user with id:{item_id} and id2:{id2}".format(item_id=item_id, id2=id2)


@app.get("/about")
def about():
    return {'data': {'about page'}}

@app.get("/data")
def data(num: int=10, sort: Optional[str] = None):  # from query parameter
    return {f'return {num} from db'}


class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = None


@app.post("/create")
def create_item(blog: Blog):
    return 
    return {"data": f"blog titled {blog.title} is created successfully  "}