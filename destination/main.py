from fastapi import FastAPI

app = FastAPI()

@app.get("/destinations")
def get_destinations():
    return [
        {"id": 1, "place": "gokarana"},
        {"id": 2, "place": "Manali"}
    ]
