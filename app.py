from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="YT Growth API")

class IdeaRequest(BaseModel):
    niche: str

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/ideas")
def ideas(req: IdeaRequest):
    return {"ideas": [f"Best {req.niche} hook", f"30-day {req.niche} plan"]}
