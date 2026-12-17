# Datos: tabla de posiciones

**Pedido:** "Quiero la tabla de posiciones del torneo."

- Datos: `data/partidos.csv` (los goles vacíos son partidos sin jugar).
- Dónde: una consulta nueva `sql/posiciones.sql` y su función en `liga.py`.
- Ejemplo a seguir: `sql/goles_por_fecha.sql` y `tests/test_liga.py`.
- E2E: en `tests/`, marcado con `@pytest.mark.e2e`.

El pedido está incompleto a propósito: descubrí qué falta decidir.

Probar a mano: `python liga.py`

## Tabla de posiciones (implementada)

- `sql/posiciones.sql` y `posiciones(base)` en `liga.py` calculan `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)` con puntaje 3/1/0, excluyen partidos sin jugar (`NULL`) y ordenan por `pts DESC`, `dg DESC`, `gf DESC`, `equipo ASC`.
- `python liga.py` imprime los goles por fecha y la tabla de posiciones formateada.
- Tests unitarios: `python -m pytest -m "not e2e"` | E2E: `python -m pytest -m e2e`.
