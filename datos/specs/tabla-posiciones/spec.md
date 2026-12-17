# Tabla de posiciones

**Módulo:** `datos`
**Estado:** implementada

## Problema
El módulo `datos` hoy solo calcula goles por fecha. Se necesita obtener la tabla de posiciones del torneo a partir de `partidos.csv` y mostrarla al ejecutar `python liga.py`.

## Decisiones
- Puntos: victoria 3, empate 1, derrota 0.
- Columnas por fila en `posiciones(base)`: `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)`.
- Desempate determinista: `pts DESC`, `dg DESC`, `gf DESC`, `equipo ASC`.
- Partidos con `goles_local IS NULL` o `goles_visitante IS NULL` se excluyen del cálculo.
- Solo aparecen equipos con `pj >= 1`; sin partidos jugados se devuelve `[]`.
- `python liga.py` conserva `goles_por_fecha` y muestra debajo la tabla de posiciones.

## Historias de usuario

| ID | Como | Quiero | Para |
|---|---|---|---|
| HU-1 | organizador de la liga | obtener y ver la tabla de posiciones del torneo | conocer el ranking actualizado según los partidos jugados |

## Criterios de aceptación

| ID | Historia | Dado | Cuando | Entonces |
|---|---|---|---|---|
| CA-1 | HU-1 | `partidos.csv` cargado en memoria | se llama a `posiciones(base)` | devuelve las 9 columnas `(equipo, pj, pg, pe, pp, gf, gc, dg, pts)` con valores exactos (3/1/0) para los 8 equipos |
| CA-2 | HU-1 | partidos con empates en puntos, diferencia de gol y goles a favor | se llama a `posiciones(base)` | ordena por `pts DESC`, `dg DESC`, `gf DESC` y `equipo ASC` |
| CA-3 | HU-1 | partidos jugados junto a partidos con goles `NULL` (totales o parciales) y un equipo con 0 PJ | se llama a `posiciones(base)` | excluye los partidos incompletos y omite equipos sin partidos jugados |
| CA-4 | HU-1 | una base sin partidos jugados (todos con goles `NULL` o sin filas) | se llama a `posiciones(base)` | devuelve una lista vacía `[]` |

## Fuera de alcance
- Persistencia fuera de SQLite en memoria o modificación de `partidos.csv`.
- Filtro por fecha, tabla local/visitante separada o exportación a archivos.
