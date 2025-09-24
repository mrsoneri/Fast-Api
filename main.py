from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def index():
    return {'data':{
        'name':'paresh',
        'age':25
    }}

@app.get("/about")
def about():
    return {'data':'about'}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}





