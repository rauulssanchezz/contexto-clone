"""
Carga embeddings de fastText (formato .vec) y genera el ranking de
similitud semántica para la palabra secreta del día.

No usamos gensim para no cargar en memoria los ~2 millones de vectores
del fichero completo de fastText: leemos el fichero línea a línea y
solo nos quedamos con las palabras que están en nuestro vocabulario.
Esto hace la carga rápida y ligera en RAM.
"""

import hashlib
import json
import os
from datetime import date
from functools import lru_cache

import numpy as np

from vocabulario import VOCABULARIO

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
VECTORS_PATH = os.path.join(DATA_DIR, "cc.es.300.vec")
RANKINGS_DIR = os.path.join(DATA_DIR, "rankings")

os.makedirs(RANKINGS_DIR, exist_ok=True)


def cargar_vectores(vocabulario: list[str]) -> dict[str, np.ndarray]:
    """
    Lee el fichero .vec de fastText y devuelve solo los vectores
    correspondientes a las palabras del vocabulario (más rápido y
    ligero que cargar el fichero entero).
    """
    if not os.path.exists(VECTORS_PATH):
        raise FileNotFoundError(
            f"No se encuentra {VECTORS_PATH}. Descarga cc.es.300.vec.gz desde "
            "https://fasttext.cc/docs/en/crawl-vectors.html, descomprímelo y "
            "colócalo en backend/data/cc.es.300.vec"
        )

    objetivo = set(vocabulario)
    vectores: dict[str, np.ndarray] = {}

    with open(VECTORS_PATH, encoding="utf-8", newline="\n", errors="ignore") as f:
        primera_linea = f.readline()  # cabecera: "num_palabras dimensiones"
        for linea in f:
            partes = linea.rstrip().split(" ")
            palabra = partes[0]
            if palabra in objetivo:
                vectores[palabra] = np.asarray(partes[1:], dtype=np.float32)
                if len(vectores) == len(objetivo):
                    break

    faltantes = objetivo - vectores.keys()
    if faltantes:
        print(f"[aviso] {len(faltantes)} palabras del vocabulario no están "
              f"en el modelo fastText y se ignorarán: {sorted(faltantes)[:10]}...")

    return vectores


def similitud_coseno(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def palabra_del_dia(vocabulario: list[str], fecha: date) -> str:
    """Elige una palabra determinista para cada fecha (misma palabra para todos)."""
    semilla = fecha.isoformat().encode("utf-8")
    hash_num = int(hashlib.sha256(semilla).hexdigest(), 16)
    indice = hash_num % len(vocabulario)
    return vocabulario[indice]


def generar_ranking(palabra_secreta: str, vectores: dict[str, np.ndarray]) -> dict[str, int]:
    """
    Calcula la similitud de la palabra secreta contra todo el vocabulario
    disponible y devuelve {palabra: posicion}, posicion 1 = la más parecida
    (la propia palabra secreta).
    """
    if palabra_secreta not in vectores:
        raise ValueError(f"'{palabra_secreta}' no tiene vector disponible")

    vec_secreta = vectores[palabra_secreta]
    similitudes = [
        (palabra, similitud_coseno(vec_secreta, vec))
        for palabra, vec in vectores.items()
    ]
    similitudes.sort(key=lambda par: -par[1])

    return {palabra: i + 1 for i, (palabra, _) in enumerate(similitudes)}


def ruta_ranking(fecha: date) -> str:
    return os.path.join(RANKINGS_DIR, f"{fecha.isoformat()}.json")


@lru_cache(maxsize=8)
def obtener_ranking(fecha_iso: str) -> dict:
    """
    Devuelve el ranking del día (lo genera si no existe todavía) junto con
    la palabra secreta. Cacheado en memoria para no releer el JSON en cada request.
    """
    fecha = date.fromisoformat(fecha_iso)
    ruta = ruta_ranking(fecha)

    if os.path.exists(ruta):
        with open(ruta, encoding="utf-8") as f:
            return json.load(f)

    palabra_secreta = palabra_del_dia(VOCABULARIO, fecha)
    vectores = cargar_vectores(VOCABULARIO)

    # Si la palabra elegida no tiene vector disponible, busca la siguiente
    # del vocabulario que sí lo tenga, para no romper el juego.
    intentos = 0
    indice = VOCABULARIO.index(palabra_secreta)
    while palabra_secreta not in vectores and intentos < len(VOCABULARIO):
        indice = (indice + 1) % len(VOCABULARIO)
        palabra_secreta = VOCABULARIO[indice]
        intentos += 1

    ranking = generar_ranking(palabra_secreta, vectores)

    resultado = {"fecha": fecha.isoformat(), "palabra_secreta": palabra_secreta, "ranking": ranking}
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False)

    return resultado
