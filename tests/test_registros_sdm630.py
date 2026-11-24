"""Pruebas unitarias para el modulo de registros SDM630 (Tarea 3)."""

import pytest

from src.registros_sdm630 import (
    POWER_SDM,
    consultar_registro,
    formatear_registro,
    normalizar_entrada,
)


@pytest.mark.parametrize(
    ("entrada", "esperado"),
    [
        ("0x00", "0x00"),
        ("0x6", "0x06"),
        ("6", "0x06"),
        ("0X06", "0x06"),
        ("0x46", "0x46"),
        ("Voltaje L1", "0x00"),
        ("corriente l1", "0x06"),
        ("frecuencia de red", "0x46"),
    ],
)
def test_normalizar_entrada(entrada: str, esperado: str) -> None:
    """Verifica normalizacion hexadecimal y por alias textuales."""
    assert normalizar_entrada(entrada) == esperado


def test_estructura_diccionario_sdm630() -> None:
    """Verifica integridad de claves y tipos numericos en POWER_SDM."""
    assert set(POWER_SDM.keys()) == {"0x00", "0x06", "0x46"}
    for registro in POWER_SDM.values():
        assert registro["data_format"] == "Float32"
        assert isinstance(registro["alarm_threshold"], float)


def test_consultar_registro_existente() -> None:
    """Verifica consulta exitosa por direccion y por nombre."""
    direccion, registro = consultar_registro("0x06")
    assert direccion == "0x06"
    assert registro is not None
    assert registro["phase"] == "L1"
    assert registro["alarm_threshold"] == 100.0


def test_consultar_registro_inexistente_no_lanza_excepcion() -> None:
    """Verifica gestion segura con .get() para claves inexistentes."""
    direccion, registro = consultar_registro("0x99")
    assert direccion == "0x99"
    assert registro is None


def test_formatear_registro_contiene_datos_clave() -> None:
    """Verifica que el formateo DUA muestre descripcion, fase y umbral."""
    _, registro = consultar_registro("0x46")
    assert registro is not None
    salida = formatear_registro("0x46", registro)
    assert "0x46" in salida
    assert "Float32" in salida
    assert "52.0 Hz" in salida
