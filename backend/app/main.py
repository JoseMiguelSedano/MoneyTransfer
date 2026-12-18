from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Ejecuta tareas al iniciar y apagar el servidor."""
    init_db()
    yield

app = FastAPI(
    title="Money Transfer API",
    lifespan=lifespan,
)


@app.get("/")
def inicio():
    """Ruta raíz para verificar que la API está activa"""
    return {"mensaje": "API Funcionando"}
