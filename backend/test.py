
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/test")
def test():
    return {"message": "Backend OK"}

@app.get("/api/onthisday/{mm}/{dd}")
def fake_data(mm: int, dd: int):
    return {
        "events": [{"year": 1941, "text": "Attaque de Pearl Harbor", "pages": []}],
        "births": [{"year": 1928, "text": "Marcel Pagnol, écrivain français", "pages": []}],
        "deaths": [{"year": 1993, "text": "Audrey Hepburn, actrice", "pages": []}]
    }