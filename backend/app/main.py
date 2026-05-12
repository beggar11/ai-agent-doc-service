from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import init_db
from app.api import documents, versions, search, qa, generate


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(title="AI Agent 文档服务", version="0.1.0", lifespan=lifespan)

app.include_router(documents.router)
app.include_router(versions.router)
app.include_router(search.router)
app.include_router(qa.router)
app.include_router(generate.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "version": "0.1.0"}
