from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from app.orchestrator import run_pipeline

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


class DesignRequest(BaseModel):
    title: str


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.post("/generate-design")
def generate_design_api(request: DesignRequest):
    try:
        return run_pipeline(request.title)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))