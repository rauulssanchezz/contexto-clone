'use client';

import { useState, FormEvent } from 'react';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

type Intento = {
  palabra: string;
  posicion: number | null;
  encontrada: boolean;
};

// Interpola entre el marino (lejos) y el oro (cerca) según la cercanía 0..1
function colorTermometro(proximidad: number): string {
  const lejos = [62, 107, 99]; // --marino
  const cerca = [201, 162, 39]; // --oro
  const mezcla = lejos.map((c, i) => Math.round(c + (cerca[i] - c) * proximidad));
  return `rgb(${mezcla.join(',')})`;
}

// Convierte una posición en el ranking a un ancho de barra 0-100 (escala logarítmica,
// porque las primeras posiciones importan mucho más que las últimas)
function proximidadDesdePosicion(posicion: number, total: number): number {
  if (total <= 1) return 1;
  const valor = 1 - Math.log(posicion) / Math.log(total);
  return Math.min(1, Math.max(0, valor));
}

export default function Pagina() {
  const [entrada, setEntrada] = useState('');
  const [intentos, setIntentos] = useState<Intento[]>([]);
  const [totalPalabras, setTotalPalabras] = useState<number>(0);
  const [cargando, setCargando] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [ganado, setGanado] = useState(false);

  const enviarIntento = async (e: FormEvent) => {
    e.preventDefault();
    const palabra = entrada.trim().toLowerCase();
    if (!palabra) return;

    if (intentos.some((i) => i.palabra === palabra)) {
      setError('Ya has probado esa palabra.');
      return;
    }

    setError(null);
    setCargando(true);
    try {
      const res = await fetch(`${API_URL}/api/intentar`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ palabra }),
      });

      if (!res.ok) throw new Error('No se pudo comprobar la palabra');

      const datos = await res.json();
      setTotalPalabras(datos.total_palabras);
      setIntentos((prev) =>
        [...prev, { palabra: datos.palabra, posicion: datos.posicion, encontrada: datos.encontrada }].sort(
          (a, b) => (a.posicion ?? Infinity) - (b.posicion ?? Infinity)
        )
      );
      if (datos.ganado) setGanado(true);
      setEntrada('');
    } catch {
      setError('Hubo un problema al conectar con el servidor.');
    } finally {
      setCargando(false);
    }
  };

  return (
    <main className="pagina">
      <header className="cabecera">
        <p className="eyebrow">Palabra del día · edición diaria</p>
        <h1 className="titulo">Sinónimo</h1>
        <p className="subtitulo">
          Hay una palabra secreta. Cada intento te dice cuánto se parece a ella —
          no por letras, sino por significado. La posición 1 es la palabra exacta.
        </p>
      </header>

      {ganado && (
        <div className="banner-ganado">
          🏆 La has encontrado en {intentos.length} intento{intentos.length === 1 ? '' : 's'}.
        </div>
      )}

      <form className="formulario" onSubmit={enviarIntento}>
        <input
          value={entrada}
          onChange={(e) => setEntrada(e.target.value)}
          placeholder="Escribe una palabra en español"
          disabled={ganado || cargando}
          autoComplete="off"
        />
        <button type="submit" disabled={ganado || cargando || !entrada.trim()}>
          {cargando ? '...' : 'Probar'}
        </button>
      </form>

      {error && <p className="mensaje-error">{error}</p>}

      {intentos.length === 0 ? (
        <div className="vacio">Todavía no has probado ninguna palabra.</div>
      ) : (
        <ul className="lista" style={{ listStyle: 'none', padding: 0, margin: 0 }}>
          {intentos.map((intento) => {
            const proximidad = intento.posicion
              ? proximidadDesdePosicion(intento.posicion, totalPalabras || 1)
              : 0;
            return (
              <li key={intento.palabra} className="fila">
                <div
                  className="fila-barra"
                  style={{
                    width: `${proximidad * 100}%`,
                    background: colorTermometro(proximidad),
                  }}
                />
                <div className="fila-contenido">
                  <span className={`fila-palabra ${intento.posicion === 1 ? 'ganadora' : ''}`}>
                    {intento.palabra}
                  </span>
                  <span className="fila-posicion">
                    {intento.encontrada ? `#${intento.posicion}` : 'fuera de vocabulario'}
                  </span>
                </div>
              </li>
            );
          })}
        </ul>
      )}

      <p className="pie">vocabulario: {totalPalabras || '—'} palabras · fastText es</p>
    </main>
  );
}
