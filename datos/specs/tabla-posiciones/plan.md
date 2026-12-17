# Plan: Tabla de posiciones

**Módulo:** `datos`
**Spec:** `spec.md`

## Archivo de código
- `datos/sql/posiciones.sql`: consulta SQL con CTE para unificar local/visitante y agregar estadísticas.
- `datos/liga.py`: función pública `posiciones(base: sqlite3.Connection) -> list[tuple]` (solo llama a `consultar`) y formateo en `__main__`.

## Enfoque
- Crear `datos/sql/posiciones.sql` usando un CTE `resultados` que una las apariciones de cada equipo como local y visitante filtrando `goles_local IS NOT NULL AND goles_visitante IS NOT NULL`.
- Agrupar por `equipo` calculando `pj`, `pg`, `pe`, `pp`, `gf`, `gc`, `dg` y `pts`, ordenando por `pts DESC, dg DESC, gf DESC, equipo ASC`.
- Agregar `posiciones(base)` en `datos/liga.py` llamando a `consultar(base, "posiciones")` y una función auxiliar corta para imprimir la tabla al ejecutar `python liga.py`.

## Estándares que aplican
- `docs/estandares/general.md`: español en dominio, sin tildes en identificadores, <= 20 líneas/función, <= 150 líneas/archivo, tests `Dado / Cuando / Entonces` sin `if`/`for`, un E2E del caso principal.
- `docs/estandares/datos.md`: SQL en `sql/posiciones.sql` con MAYÚSCULAS, cláusula por línea, sin `SELECT *`, alias con `AS`, CTE (`WITH ... AS`), <= 40 líneas; type hints (`sqlite3.Connection`, `list[tuple]`) y docstring de 1 línea en Python; tests `test_ca<N>_<frase>`.

## Riesgos y casos borde
- Partido con un solo gol `NULL` (dato parcial): debe quedar excluido exigiendo ambos goles `IS NOT NULL`.
- Empate total en `pts`, `dg` y `gf`: el cuarto criterio `equipo ASC` garantiza orden determinista.
- Base sin partidos jugados: `GROUP BY` sobre conjunto vacío devuelve `[]` sin filas nulas.
