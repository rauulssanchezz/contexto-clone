# Sinónimo — clon de Contexto en español

## Estructura

```
backend/     API en FastAPI (ranking semántico con fastText)
frontend/    Interfaz en Next.js
```

## 1. Backend

### 1.1 Descargar los vectores de fastText

```bash
cd backend/data
curl -O https://dl.fbaipublicfiles.com/fasttext/vectors-crawl/cc.es.300.vec.gz
gunzip cc.es.300.vec.gz
```

Esto descarga ~1.3 GB comprimidos (~4.5 GB descomprimidos). La carga en el
backend solo se queda con las palabras de `vocabulario.py`, así que el uso
de RAM en producción es mínimo — el fichero grande solo se lee una vez al
generar el ranking del día.

### 1.2 Instalar dependencias y arrancar

```bash
cd backend
python -m venv venv
source venv/bin/activate      # en Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

La primera petición del día tardará unos segundos (genera el ranking).
Las siguientes son instantáneas porque el resultado se cachea en
`backend/data/rankings/<fecha>.json`.

## 2. Frontend

```bash
cd frontend
npm install
cp .env.local.example .env.local
npm run dev
```

Abre http://localhost:3000

## Cómo funciona

1. Cada día se elige una "palabra secreta" de forma determinista (según la fecha).
2. Se calcula la similitud coseno de esa palabra contra todo el vocabulario
   y se guarda como un ranking (`{palabra: posición}`).
3. Cuando el usuario prueba una palabra, el backend solo consulta ese
   diccionario ya calculado — no hay cálculo pesado en cada intento.
4. Posición 1 = la palabra secreta exacta = partida ganada.

## Siguientes pasos posibles (fuera del MVP actual)

- Guardar el histórico de partidas del usuario (necesitaría una base de datos).
- Sistema de pistas.
- Ampliar el vocabulario en `backend/vocabulario.py` (cuantas más palabras,
  más granular es el ranking).
