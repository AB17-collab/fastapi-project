from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def index():
    return {"data": {'name': 'Arnab Deb'}}

@app.get("/about")
def hello():
    return {"data": "about page"}

