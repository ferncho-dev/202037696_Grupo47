"""Pruebas unitarias para el modulo de control de presion (Tarea 2)."""

import pytest

from src.control_presion import (
    evaluar_presion,
    simular_presion,
    simular_presion_optimizada,
)


@pytest.mark.parametrize(
    ("presion", "estado_esperado", "delta_esperado", "abortado_esperado"),
    [
        (1.99, "BAJA", 0.5, False),
        (2.00, "NOMINAL", 0.1, False),
        (4.50, "NOMINAL", 0.1, False),
        (4.51, "ALTA", -0.8, False),
        (5.99, "ALTA", -0.8, False),
        (6.00, "CRITICO", 0.0, True),
        (6.01, "CRITICO", 0.0, True),
    ],
)
def test_fronteras_evaluacion_presion(
    presion: float,
    estado_esperado: str,
    delta_esperado: float,
    abortado_esperado: bool,
) -> None:
    """Verifica todos los valores frontera definidos en el escenario 2."""
    estado, _, delta, abortado = evaluar_presion(presion)
    assert estado == estado_esperado
    assert delta == delta_esperado
    assert abortado is abortado_esperado


def test_simulacion_nominal_diez_lecturas() -> None:
    """Valida que la simulacion desde 1.0 bar complete 10 lecturas."""
    historial = simular_presion(presion_inicial=1.0, modo_verbose=False)
    assert len(historial) == 10
    assert historial[0].presion_bar == 1.0
    assert historial[-1].presion_bar == 2.7
    assert historial[-1].abortado is False


def test_simulacion_aborta_en_primera_lectura_critica() -> None:
    """Valida prioridad absoluta de parada en presion >= 6.0 bar."""
    historial = simular_presion(presion_inicial=6.0, modo_verbose=False)
    assert len(historial) == 1
    assert historial[0].estado == "CRITICO"
    assert historial[0].abortado is True


def test_transicion_nominal_a_purga() -> None:
    """Comprueba la transicion 4.50 -> 4.60 -> 3.80 bar."""
    historial = simular_presion(
        presion_inicial=4.5,
        max_lecturas=3,
        modo_verbose=False,
    )
    presiones = [evento.presion_bar for evento in historial]
    assert presiones == [4.5, 4.6, 3.8]


def test_equivalencia_version_optimizada() -> None:
    """Verifica que la version optimizada produce el mismo resultado."""
    presion_final, lecturas, abortado = simular_presion_optimizada(1.0)
    assert presion_final == 2.8
    assert lecturas == 10
    assert abortado is False

    presion_crit, lecturas_crit, abortado_crit = simular_presion_optimizada(
        6.0
    )
    assert presion_crit == 6.0
    assert lecturas_crit == 1
    assert abortado_crit is True
