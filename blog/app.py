from fastapi import FastAPI

app = FastAPI()

blogs = {
  'blog1':{
    "name":"First blog",
    "title":"This is my first blog"
  },
  'blog2':{
    "name":"Second blog",
    "title":"This is my Second blog"
  },
  'blog3':{
    "name":"Third blog",
    "title":"This is my Third blog"
  }
}

@app.get("/")
def welcome_message():
  return({"message":"Welcome to my blog API"})

@app.get("/all_blogs")
def welcome_message():
  return({"message":"Welcome to my blog API"})
