# Revisión — `datos / tabla-posiciones`

> Copia en la raíz del repositorio de `datos/specs/tabla-posiciones/revision.md` según el requisito de entrega.

**Spec revisada:** `datos/specs/tabla-posiciones/` (`spec.md`, `plan.md`, `tasks.md`)  
**Estándares revisados:** `docs/estandares/general.md`, `docs/estandares/datos.md`  
**Agente:** `revisor` (contexto limpio, solo lectura)

## Resultado contra la spec (`revisor.md`)

1. **Historias de usuario:** `HU-1` **cumplida** — probada por `test_hu1_muestra_la_tabla_de_posiciones_de_punta_a_punta` (`datos/tests/test_e2e.py`).
2. **Criterios de aceptación:** `CA-1` **cumplido** (`test_ca1_calcula_puntos_y_estadisticas_de_partidos_csv`), `CA-2` **cumplido** (`test_ca2_ordena_por_puntos_dg_gf_y_equipo`), `CA-3` **cumplido** (`test_ca3_excluye_partidos_sin_jugar_y_equipos_con_cero_pj`), `CA-4` **cumplido parcialmente** (`test_ca4_devuelve_vacio_sin_partidos_jugados` prueba todos `NULL`, pero no tabla sin filas).
3. **T3 (prueba humana):** **cumplida** — marcada `[x]` en `tasks.md` y aprobada explícitamente antes de escribir T4 (E2E).
4. **Tareas de `tasks.md`:** `T1`–`T5` todas marcadas `[x]` y coinciden con lo implementado (`test_liga.py`, `posiciones.sql` + `liga.py`, prueba humana, `test_e2e.py`, `datos/README.md` y `spec.md` en estado `implementada`).
5. **Casos borde sin test:** tabla `partidos` vacía con 0 filas (variante explícita de `CA-4`); `formatear_posiciones` con lista vacía o nombre de equipo `> 12` caracteres; orden relativo en stdout (`goles_por_fecha` arriba y tabla debajo en un mismo E2E).
6. **Código que existe solo para que un test pase:** ninguno detectado.
7. **Cambios fuera del alcance de la spec:** `docs/estandares/datos.md` figuraba modificado en el working tree al momento de la revisión (corresponde al paso previo de personalización de estándares de la consigna; conviene commitearlo separado de la tarea del módulo).

## Cumplimiento contra `general.md` y `datos.md`

- **`datos.md`:** **Cumple sin desvíos** en `datos/`. Nombres (`snake_case`, `UPPER_SNAKE_CASE`, `sql/posiciones.sql`, `test_ca<N>_*`, `@pytest.mark.e2e`), arquitectura (`posiciones` solo llama a `consultar`, SQL en `sql/`, SQLite en memoria, sin dependencias nuevas), SQL (MAYÚSCULAS, cláusula por línea, sin `SELECT *`, alias con `AS`, CTE `WITH resultados AS`, `IS NOT NULL` explícito en local y visitante, 24 líneas ≤ 40) y Python (type hints con `sqlite3.Connection` y `list[tuple]`, docstrings de 1 línea en funciones nuevas, orden determinista, `pathlib.Path`).
- **`general.md`:** Cumple idioma, sin tildes/ñ en identificadores, límites (funciones ≤ 20 líneas, `liga.py` 61 ≤ 150, `test_liga.py` 83 ≤ 200, `test_e2e.py` 34 ≤ 200, ≤ 3 parámetros, anidamiento ≤ 2), `# Dado / # Cuando / # Entonces`, sin `if`/`for` en tests, 1 E2E nuevo y sin commits hechos por el agente.
  - **Desvíos menores detectados:**
    1. *Alcance / commit separado:* `docs/estandares/datos.md` debe quedar en su commit previo antes del commit de la tarea `datos`.
    2. *Sin números/textos mágicos (menor):* en `datos/liga.py`, la plantilla de anchos (`:<12`, `:>2`, `:>3`) está embebida en el f-string en lugar de una constante junto a `ENCABEZADO_POSICIONES`.
    3. *Observación menor:* `test_ca3` y `test_ca4` reutilizan los nombres de equipos del fixture `partidos.csv`, mientras `test_ca2` usa nombres neutros (`alfa`–`omega`).

## Comentarios para la clase

- Definir los estándares en `docs/estandares/datos.md` antes del Grill guió directamente la consulta con CTE (`WITH resultados AS`) y los type hints en Python sin tener que corregirlo después.
- Respetar las 3 pausas (Grill → aprobación de spec → prueba humana antes del E2E) mantuvo el alcance chico y permitió verificar la tabla en consola antes de automatizar el E2E.
- El agente revisor con contexto limpio aportó valor real: detectó la variante sin filas en `CA-4`, los anchos embebidos en `formatear_posiciones` y recordó separar en commits distintos la edición de `docs/estandares/datos.md` de la implementación del módulo.
