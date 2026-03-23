from typing import List
from pydantic import BaseModel

class BlogBase(BaseModel):
    title: str
    content: str
    published: bool = None
    
class Blog(BlogBase):
    class Config:
        orm_mode = True


class User(BaseModel):
    name: str
    email: str
    age: int
    password: str

class ShowUser(BaseModel):
    id: int
    name: str
    email: str
    age: int
    blogs: List[Blog]=[]
    class Config:
        orm_mode = True

class ShowBlog(BaseModel):
    title: str
    content: str
    creator: ShowUser

    class Config:
        orm_mode = True


class Login(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None