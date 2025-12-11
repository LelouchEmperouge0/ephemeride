# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import httpx
import calendar
from urllib.parse import quote  # ← ajout ici

app = FastAPI(title="Éphéméride Historique - API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

WIKI_API_BASE = "https://fr.wikipedia.org/api/rest_v1/feed/onthisday"

@app.get("/api/onthisday/{mm}/{dd}")
async def get_on_this_day(mm: int, dd: int):
    if not (1 <= mm <= 12):
        return {"error": "Mois invalide"}
    if not (1 <= dd <= 31):
        return {"error": "Jour invalide"}
    if dd > calendar.monthrange(2023, mm)[1]:
        return {"error": "Date invalide (ex: 31 avril)"}

    types = ["events", "births", "deaths"]
    result = {}

    headers = {
        "User-Agent": "Ephemeride Divin (divintona@gmail.com) - Projet personnel"
    }

    async with httpx.AsyncClient(headers=headers, timeout=10.0) as client:
        for t in types:
            try:
                response = await client.get(f"{WIKI_API_BASE}/{t}/{mm}/{dd}")
                if response.status_code == 200:
                    data = response.json()
                    items = data.get(t, [])
                    cleaned = []
                    for item in items:
                        year = item.get("year")
                        text = item.get("text", "")
                        if year is None:
                            continue
                        pages = []
                        for page in item.get("pages", []):
                            title = page.get("title")
                            wiki_url = None
                            if title:
                                wiki_url = f"https://fr.wikipedia.org/wiki/{quote(title)}"
                            thumb = page.get("thumbnail", {}).get("source") if page.get("thumbnail") else None
                            pages.append({
                                "title": title,
                                "thumbnail": thumb,
                                "wiki_url": wiki_url
                            })
                        cleaned.append({
                            "year": year,
                            "text": text,
                            "pages": pages
                        })
                    result[t] = cleaned
                else:
                    result[t] = []
            except Exception:
                result[t] = []

    return result