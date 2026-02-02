from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


posts: list[dict] = [
    {
        "id": 1,
        "author": "Bakdaulet Omirzak",
        "title": "ASEL TOP",
        "content": "this is test txt",
        "data_posted": "January 26, 2026",
    },
    {
      "id": 2,
       "author": "Jahn Doe",
        "title": "Python is great for web development",
        "content": "Test of John",
        "data_posted": "January 26, 2026",
    },
]

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(request,
                                      "home.html",
                                      {"posts": posts, "title": "Home"}
                                      )

@app.get("/api/posts")
def get_posts():
    return posts