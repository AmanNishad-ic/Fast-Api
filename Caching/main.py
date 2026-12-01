
from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import time
app = FastAPI()

#Chache Storge
cacha_data = []
last_fetch = 0

@app.get("/news")
def get_news():
    global cacha_data, last_fetch
    start = time.time()
    if time.time() - last_fetch > 60:
        print ("Fetching Frwsh Data")
       
        url = "https://indianexpress.com"
        response = requests.get(url)
        shop = BeautifulSoup(response.text,"html.parser")
        cacha_data = [
            item.text for item in shop.find_all("a",class_ = "article-click topblockNews__sidebarLink")
        ]
        last_fetch = time.time()
    else:
        print("Using catche Data")
    end = time.time()
    time_taken = round(end-start,4)
    print("time_taken", time_taken)
    return{
        "time_taken": time_taken,
        "data" : cacha_data
    }