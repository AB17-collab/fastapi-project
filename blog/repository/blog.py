from sqlalchemy.orm import Session
from blog.routers import blog
from .. import database
from fastapi import Depends, HTTPException, status
from .. import models, schemas

def get_all(db: Session = Depends(database.get_db)):
    blogs = db.query(models.Blog).all()
    return blogs

def create(request: schemas.Blog, db: Session = Depends(database.get_db)):
    new_blog = models.Blog(title=request.title, content=request.content, published=request.published,user_id=1)
    db.add(new_blog)
    db.commit()
    db.refresh(new_blog)
    return {"data": new_blog.id, "title": new_blog.title, "content": new_blog.content, "published": new_blog.published, "user_id": new_blog.user_id}


def update(id: int, request: schemas.Blog, db: Session = Depends(database.get_db)):
    blog_query = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog_query.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")
    blog_query.update({'title': request.title, 'content': request.content, 'published': request.published})
    db.commit()
    return {"data": blog_query.first()}

def show(id: int, db: Session = Depends(database.get_db), status_code=status.HTTP_200_OK):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")
    return blog

def destroy(id: int, db: Session = Depends(database.get_db)):
    blog = db.query(models.Blog).filter(models.Blog.id == id)
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Blog with id {id} not found")
    
    blog.delete(synchronize_session=False)
    db.commit()
    return 'done'