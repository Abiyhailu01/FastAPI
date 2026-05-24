from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from fastapi import FastAPI, Response, status, HTTPException, Depends

from .database import engine, get_db
from sqlalchemy.orm import Session
from . import models, schemas, utils

from .routers import post, user, auth



models.Base.metadata.create_all(bind=engine)



class Post(BaseModel):
    title: str
    content: str
    published: bool = True


while True:
    try:
        conn = psycopg2.connect(host='localhost', database='fastapi', user='abiywold', password='pg123', cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print("Database connection was successful!")
        break
    except Exception as error:
        print("Connecting to database failed")
        print("Error: ", error)





my_posts = [{"title": "title of post1", "content": "content of post1", "id": 1}, {"title": "favorite foods", "content": "I like pizza", "id": 2} ]
app = FastAPI()

def find_post(id):
    for p in my_posts:
        if p["id"] == id:
            return p

def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p['id'] == id:
            return i

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)



@app.get("/")
def root():
    return {"message": "Hello World from Alien!!!??"}

















    

    

   














