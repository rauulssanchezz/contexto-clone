from datetime import date

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from ranking import obtener_ranking

app = FastAPI(title="Contexto Clon API")

# En producción, restringe esto al dominio real de tu frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class IntentoRequest(BaseModel):
    palabra: str


class IntentoResponse(BaseModel):
    palabra: str
    encontrada: bool
    posicion: int | None
    ganado: bool
    total_palabras: int


@app.get("/api/salud")
def salud():
    return {"ok": True}


@app.post("/api/intentar", response_model=IntentoResponse)
def intentar(payload: IntentoRequest):
    palabra = payload.palabra.strip().lower()
    if not palabra:
        raise HTTPException(status_code=400, detail="Palabra vacía")

    datos = obtener_ranking(date.today().isoformat())
    ranking = datos["ranking"]

    posicion = ranking.get(palabra)
    encontrada = posicion is not None

    return IntentoResponse(
        palabra=palabra,
        encontrada=encontrada,
        posicion=posicion,
        ganado=(posicion == 1),
        total_palabras=len(ranking),
    )
