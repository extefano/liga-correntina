from operator import itemgetter
import sqlite3

import liga
from liga import cargar, goles_por_fecha


def crear_base_partidos(filas: list[tuple]) -> sqlite3.Connection:
    """Crea una base SQLite en memoria con los partidos indicados."""
    base = sqlite3.connect(":memory:")
    base.execute(
        "CREATE TABLE partidos (fecha INTEGER, local TEXT, visitante TEXT,"
        " goles_local INTEGER, goles_visitante INTEGER)"
    )
    base.executemany("INSERT INTO partidos VALUES (?, ?, ?, ?, ?)", filas)
    return base


def test_suma_los_goles_de_los_partidos_jugados():
    assert goles_por_fecha(cargar()) == [(1, 10), (2, 8)]


def test_ca1_calcula_puntos_y_estadisticas_de_partidos_csv():
    # Dado
    base = cargar()
    esperado = [
        ("boca-unidos", 2, 1, 1, 0, 4, 1, 3, 4),
        ("sportivo", 2, 1, 1, 0, 3, 1, 2, 4),
        ("camba-cua", 2, 1, 1, 0, 4, 3, 1, 4),
        ("mandiyu", 2, 1, 1, 0, 2, 1, 1, 4),
        ("alvear", 2, 1, 0, 1, 1, 3, -2, 3),
        ("boca", 2, 0, 2, 0, 3, 3, 0, 2),
        ("river", 2, 0, 0, 2, 1, 3, -2, 0),
        ("curupay", 2, 0, 0, 2, 0, 3, -3, 0),
    ]
    # Cuando
    tabla = liga.posiciones(base)
    # Entonces
    assert tabla == esperado


def test_ca2_ordena_por_puntos_dg_gf_y_equipo():
    # Dado
    base = crear_base_partidos([
        (1, "delta", "omega", 2, 0),
        (1, "gamma", "psi", 2, 1),
        (1, "beta", "chi", 1, 0),
        (1, "alfa", "phi", 1, 0),
    ])
    # Cuando
    tabla = liga.posiciones(base)
    # Entonces
    assert list(map(itemgetter(0), tabla)) == [
        "delta", "gamma", "alfa", "beta", "psi", "chi", "phi", "omega"
    ]


def test_ca3_excluye_partidos_sin_jugar_y_equipos_con_cero_pj():
    # Dado
    base = crear_base_partidos([
        (1, "camba-cua", "river", 2, 0),
        (2, "camba-cua", "mandiyu", None, None),
        (2, "river", "boca", 1, None),
        (2, "alvear", "curupay", None, 2),
    ])
    # Cuando
    tabla = liga.posiciones(base)
    # Entonces
    assert tabla == [
        ("camba-cua", 1, 1, 0, 0, 2, 0, 2, 3),
        ("river", 1, 0, 0, 1, 0, 2, -2, 0),
    ]


def test_ca4_devuelve_vacio_sin_partidos_jugados():
    # Dado
    base = crear_base_partidos([
        (1, "camba-cua", "mandiyu", None, None),
    ])
    # Cuando
    tabla = liga.posiciones(base)
    # Entonces
    assert tabla == []
