from fastapi import FastAPI

app = FastAPI()

@app.get("/book")
def book():
    return {"message": "Booking Confirmed!"}
