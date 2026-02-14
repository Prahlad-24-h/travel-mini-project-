from fastapi import FastAPI
import requests
import os
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    dest_service = os.getenv("DEST_SERVICE")
    book_service = os.getenv("BOOK_SERVICE")

    destinations = requests.get(dest_service).json()
    booking = requests.get(book_service).json()

    html = "<h1>🌍 Travel Website</h1>"
    for d in destinations:
        html += f"<p>{d['place']}</p>"
    html += f"<h2>{booking['message']}</h2>"

    return html
