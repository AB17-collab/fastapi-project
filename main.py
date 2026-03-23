from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import uvicorn

app = FastAPI()

@app.get("/")
def index():
    return {"data": "Bloglist"}

@app.get("/blog")
def blog(limit: int = 10, published: bool = True, sort: Optional[str] = None):
    if published:
        return {"data": f"Showing {limit} published blogs"}
    else:
        return {"data": "It has not been published yet"}

@app.get("/blog/unpublished")
def unpublished():
    return {"data": "Unpublished blogs"}

@app.get("/blog/{id}")
def show(id: int):
    return {"data": id}

@app.get("/blog/{id}/comments")
def comments(id: int):
    return {"data": f"Comments for blog {id}"}


@app.get("/about")
def about():
    return {"data": "This is the about page"}

class Blog(BaseModel):
    title: str
    content: str
    published: Optional[bool] = None

@app.post("/blog/new")
def create_blog(blog: Blog):
    return {"data": {'title': blog.title, 'content': blog.content, 'published': blog.published}}




# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="127.0.0.1", port=9000)