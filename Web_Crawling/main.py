# import requests
# from bs4 import BeautifulSoup
# url = "http://example.com"

# response = requests.get(url)

# shop = BeautifulSoup(requests.text,"html.parse")
# print(shop.title.text)

from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/news")
def get_news():
    url = "https://indianexpress.com"
    response = requests.get(url)
    shop = BeautifulSoup(response.text,"html.parser")
    title = []
    for item in shop.find_all(class_="topblockNews__sidebarTitle"):
        title.append(item.text)
    return{
        "news" : title
        }