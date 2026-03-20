from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import scenarios, analysis
from app.core.settings import settings

app = FastAPI(title="AegisAI")


@app.get("/health")
def health():
    return {"status": "ok"}


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scenarios.router)
app.include_router(analysis.router)
