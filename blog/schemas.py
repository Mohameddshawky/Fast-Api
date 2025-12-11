from pydantic import BaseModel  




class BlogBase(BaseModel):
    title: str
    body: str



class Blog(BlogBase):
    class Config():  # used to tell pydantic to work with ORM objects
        orm_mode = True

class User(BaseModel):
    name:str
    email:str
    password:str     

class ShowUser(BaseModel):
    name:str
    email:str
    blogs:list[Blog]  #to show list of blogs created by user
    class Config():#used to tell pydantic to work with ORM objects
        orm_mode = True



class ShowBlog(Blog):  
    creator:ShowUser
    class Config():#used to tell pydantic to work with ORM objects
        orm_mode = True
    

class login(BaseModel):
    username:str
    password:str    


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None
