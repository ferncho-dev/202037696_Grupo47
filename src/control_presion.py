"""Modulo de control de presion en red de gas natural (Tarea 2).

Escenario 2: Simulador de dosificacion de presion basado en el
transductor XMLP010BC71F (Telemecanique Sensors, rango 0-10 bar).
Normalizado bajo PEP 8 (maximo 79 caracteres por linea) e integrando
criterios de accesibilidad DUA para operarios de planta.
"""

from dataclasses import dataclass

UMBRAL_BAJO = 2.0
UMBRAL_NOMINAL_MAX = 4.5
UMBRAL_CRITICO = 6.0

DELTA_INYECCION = 0.5
DELTA_NOMINAL = 0.1
DELTA_PURGA = -0.8

MAX_LECTURAS_DEFECTO = 10


@dataclass(frozen=True)
class EventoPresion:
    """Representa una lectura procesada por el lazo de control."""

    lectura: int
    presion_bar: float
    estado: str
    accion: str
    delta_bar: float
    abortado: bool


def evaluar_presion(presion_bar: float) -> tuple[str, str, float, bool]:
    """Clasifica la lectura de presion y determina la accion de control.

    La condicion critica (presion >= 6.0 bar) tiene prioridad absoluta
    sobre los demas intervalos para proteger la integridad de la red.
    """
    if presion_bar >= UMBRAL_CRITICO:
        return (
            "CRITICO",
            "CRITICO: Ruptura inminente. Abortar.",
            0.0,
            True,
        )
    if presion_bar < UMBRAL_BAJO:
        return (
            "BAJA",
            "Accion: Inyectando presion a la red",
            DELTA_INYECCION,
            False,
        )
    if UMBRAL_BAJO <= presion_bar <= UMBRAL_NOMINAL_MAX:
        return (
            "NOMINAL",
            "Accion: Flujo nominal estabilizado",
            DELTA_NOMINAL,
            False,
        )
    return (
        "ALTA",
        "Accion: Purga de emergencia abierta",
        DELTA_PURGA,
        False,
    )


def simular_presion(
    presion_inicial: float = 1.0,
    max_lecturas: int = MAX_LECTURAS_DEFECTO,
    modo_verbose: bool = True,
) -> list[EventoPresion]:
    """Ejecuta la simulacion acotada de control de presion.

    Parametros:
        presion_inicial: Presion inicial en bar (por defecto 1.0).
        max_lecturas: Maximo de lecturas del ciclo (por defecto 10).
        modo_verbose: Si es True, imprime trazas legibles en consola.

    Retorna:
        Lista de objetos EventoPresion con el historial de la corrida.
    """
    presion = float(presion_inicial)
    historial: list[EventoPresion] = []

    for indice in range(max_lecturas):
        estado, accion, delta, abortado = evaluar_presion(presion)
        evento = EventoPresion(
            lectura=indice + 1,
            presion_bar=presion,
            estado=estado,
            accion=accion,
            delta_bar=delta,
            abortado=abortado,
        )
        historial.append(evento)

        if modo_verbose:
            print(
                f"Lectura {evento.lectura:02d}: "
                f"{evento.presion_bar:.2f} bar | Estado: {evento.estado}"
            )
            print(f"  {evento.accion}")

        if abortado:
            break

        presion = round(presion + delta, 2)

    return historial


def simular_presion_optimizada(
    presion_inicial: float = 1.0,
    max_lecturas: int = MAX_LECTURAS_DEFECTO,
) -> tuple[float, int, bool]:
    """Version optimizada para ejecucion de alta frecuencia en CPU.

    Evita asignacion de objetos intermedios, formato de cadenas y
    operaciones de E/S en el bucle critico, devolviendo el estado
    final (presion_final, lecturas_procesadas, abortado).
    """
    presion = float(presion_inicial)
    umbral_critico = UMBRAL_CRITICO
    umbral_bajo = UMBRAL_BAJO
    umbral_nom = UMBRAL_NOMINAL_MAX

    for lectura in range(1, max_lecturas + 1):
        if presion >= umbral_critico:
            return presion, lectura, True
        if presion < umbral_bajo:
            presion = round(presion + DELTA_INYECCION, 2)
        elif presion <= umbral_nom:
            presion = round(presion + DELTA_NOMINAL, 2)
        else:
            presion = round(presion + DELTA_PURGA, 2)

    return presion, max_lecturas, False


if __name__ == "__main__":
    simular_presion()
