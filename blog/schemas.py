from pydantic import BaseModel  




class Blog(BaseModel):
    title: str
    body: str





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
    