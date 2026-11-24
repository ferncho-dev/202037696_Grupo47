"""Modulo de mapeo de registros Modbus Eastron SDM630 (Tarea 3).

Escenario 4: Analizador de redes trifasicas Eastron SDM630.
Consulta segura del mapa de registros mediante .get(), normalizacion
flexible de entradas (DUA) y limite de intentos bajo estandar PEP 8.
"""

from typing import Any

POWER_SDM: dict[str, dict[str, Any]] = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250.0,
        "unit": "V",
        "description": "Voltaje L1 (V)",
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100.0,
        "unit": "A",
        "description": "Corriente L1 (A)",
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52.0,
        "unit": "Hz",
        "description": "Frecuencia de red (Hz)",
    },
}

ALIAS_REGISTROS: dict[str, str] = {
    "voltaje l1": "0x00",
    "voltaje": "0x00",
    "v": "0x00",
    "corriente l1": "0x06",
    "corriente": "0x06",
    "a": "0x06",
    "frecuencia de red": "0x46",
    "frecuencia": "0x46",
    "hz": "0x46",
}

MAX_INTENTOS = 5


def normalizar_entrada(entrada: str) -> str:
    """Normaliza una direccion hexadecimal o alias textual.

    Convierte entradas como '0x6', '6' o '0X06' en '0x06'. Si el texto
    no corresponde a un valor hexadecimal, lo devuelve en minusculas.
    """
    texto = entrada.strip().lower()
    if not texto:
        return ""
    if texto in ALIAS_REGISTROS:
        return ALIAS_REGISTROS[texto]
    try:
        return f"0x{int(texto, 16):02x}"
    except ValueError:
        return texto


def consultar_registro(entrada: str) -> tuple[str, dict[str, Any] | None]:
    """Consulta un registro del SDM630 de forma segura usando .get().

    Retorna una tupla (direccion_normalizada, registro_o_none) sin
    lanzar KeyError ante entradas inexistentes.
    """
    direccion = normalizar_entrada(entrada)
    registro = POWER_SDM.get(direccion)
    return direccion, registro


def formatear_registro(direccion: str, registro: dict[str, Any]) -> str:
    """Construye una salida legible y accesible del registro."""
    desc = registro.get("description", "Sin descripcion")
    fase = registro.get("phase", "N/D")
    formato = registro.get("data_format", "N/D")
    umbral = registro.get("alarm_threshold", "N/D")
    unidad = registro.get("unit", "")

    lineas = [
        f"\nRegistro {direccion} - {desc}",
        f"  Fase            : {fase}",
        f"  Formato de dato : {formato}",
        f"  Umbral alarma   : {umbral} {unidad}".rstrip(),
    ]
    return "\n".join(lineas)


def ejecutar_consulta_interactiva(max_intentos: int = MAX_INTENTOS) -> None:
    """Inicia la interfaz interactiva de consulta segura por consola."""
    direcciones = ", ".join(POWER_SDM)
    nombres = "voltaje l1, corriente l1, frecuencia de red"

    print("Consulta de registros Eastron SDM630")
    print(f"Direcciones disponibles : {direcciones}")
    print(f"Nombres disponibles     : {nombres}")
    print(f"Limite de intentos      : {max_intentos}\n")

    for intento in range(1, max_intentos + 1):
        prompt = (
            f"[{intento}/{max_intentos}] Direccion hex o nombre "
            "(escriba 'salir' para terminar): "
        )
        entrada = input(prompt)
        if entrada.strip().lower() == "salir":
            print("Consulta terminada por el operario.")
            return

        direccion, registro = consultar_registro(entrada)
        if registro is None:
            print(
                f"Error controlado: '{entrada}' no existe en el mapa "
                "del SDM630."
            )
        else:
            print(formatear_registro(direccion, registro))

    print("\nSe alcanzo el maximo de intentos. Programa finalizado.")


if __name__ == "__main__":
    ejecutar_consulta_interactiva()
