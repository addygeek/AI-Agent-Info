from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from database import init_db
from api.routes import router
import uvicorn

app = FastAPI(title="Adaptive AI Learning Planner Agent")

app.include_router(router)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.on_event("startup")
def startup():
    init_db()
    # Pre-load knowledge base in background
    try:
        from rag.knowledge_base import load_knowledge_base
        load_knowledge_base()
    except Exception:
        pass  # Will load on first query


@app.get("/")
def root():
    return FileResponse("static/index.html")


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
