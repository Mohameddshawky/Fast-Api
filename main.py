from fastapi import FastAPI 



app = FastAPI() 

@app.get("/") 
def index():
    return "hello world"

@app.get("/user/{item_id}")
def get_item(item_id: int):
    return "user with id:{item_id}".format(item_id=item_id)


@app.get("/about")
def about():
    return {'data': {'about page'}}




