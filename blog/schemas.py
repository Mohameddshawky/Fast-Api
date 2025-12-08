from pydantic import BaseModel  




class Blog(BaseModel):
    title: str
    body: str


class ShowBlog(Blog):  
    
    class Config():#used to tell pydantic to work with ORM objects
        orm_mode = True


class User(BaseModel):
    name:str
    email:str
    password:str        