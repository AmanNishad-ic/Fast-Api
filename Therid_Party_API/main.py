# import requests

# response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

# data = response.json()
# print(data)

from fastapi import FastAPI
import requests

app = FastAPI()

#Get ALL data
@app.get("/posts")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)
    return response.json()

#Get single data
@app.get("/post/{post_id}")
def get_post(post_id:int):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)
    return response.json()
