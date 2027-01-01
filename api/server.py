from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from training.model import recommend

FOLDER = Path(__file__).resolve().parent.parent / "frontend"

app = FastAPI()

@app.get("/")
def home():
    return FileResponse(FOLDER / "index.html")

@app.get("/style.css")
def style():
    return FileResponse(FOLDER / "style.css")

@app.get("/script.js")
def script():
    return FileResponse(FOLDER / "script.js")

@app.get("/recommend")
def get_recommendations(movie: str):
    match, suggestions = recommend(movie)

    if match is None:
        raise HTTPException(status_code=404, detail="Movie not found. Please check the spelling.")

    return {"match": match, "suggestions": suggestions}
