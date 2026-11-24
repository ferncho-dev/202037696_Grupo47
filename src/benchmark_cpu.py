"""Modulo de evaluacion de rendimiento y marcas de tiempo de CPU.

Compara el tiempo de reloj (perf_counter) y el tiempo de CPU
(process_time) entre la implementacion estructurada base y la
implementacion optimizada del sistema de control de presion, asi como
el costo de consulta en diccionarios O(1) del analizador SDM630.
"""

import time
from dataclasses import dataclass

from src.control_presion import (
    simular_presion,
    simular_presion_optimizada,
)
from src.registros_sdm630 import consultar_registro

ITERACIONES_DEFECTO = 20_000


@dataclass(frozen=True)
class ResultadoBenchmark:
    """Almacena las metricas de tiempo de una prueba de rendimiento."""

    nombre: str
    iteraciones: int
    wall_ms: float
    cpu_ms: float


def medir_control_base(
    iteraciones: int = ITERACIONES_DEFECTO,
) -> ResultadoBenchmark:
    """Mide la version estructurada (con objetos EventoPresion)."""
    t0_wall = time.perf_counter()
    t0_cpu = time.process_time()

    for _ in range(iteraciones):
        simular_presion(presion_inicial=1.0, modo_verbose=False)

    wall_ms = (time.perf_counter() - t0_wall) * 1000.0
    cpu_ms = (time.process_time() - t0_cpu) * 1000.0
    return ResultadoBenchmark(
        nombre="Control presion (base estructurada)",
        iteraciones=iteraciones,
        wall_ms=round(wall_ms, 3),
        cpu_ms=round(cpu_ms, 3),
    )


def medir_control_optimizado(
    iteraciones: int = ITERACIONES_DEFECTO,
) -> ResultadoBenchmark:
    """Mide la version optimizada sin asignacion de objetos por paso."""
    t0_wall = time.perf_counter()
    t0_cpu = time.process_time()

    for _ in range(iteraciones):
        simular_presion_optimizada(presion_inicial=1.0)

    wall_ms = (time.perf_counter() - t0_wall) * 1000.0
    cpu_ms = (time.process_time() - t0_cpu) * 1000.0
    return ResultadoBenchmark(
        nombre="Control presion (optimizada CPU)",
        iteraciones=iteraciones,
        wall_ms=round(wall_ms, 3),
        cpu_ms=round(cpu_ms, 3),
    )


def medir_consulta_sdm630(
    iteraciones: int = ITERACIONES_DEFECTO,
) -> ResultadoBenchmark:
    """Mide la consulta segura O(1) sobre el diccionario del SDM630."""
    entradas = ("0x00", "0x06", "0x46", "voltaje l1", "0x99")
    t0_wall = time.perf_counter()
    t0_cpu = time.process_time()

    for indice in range(iteraciones):
        consultar_registro(entradas[indice % len(entradas)])

    wall_ms = (time.perf_counter() - t0_wall) * 1000.0
    cpu_ms = (time.process_time() - t0_cpu) * 1000.0
    return ResultadoBenchmark(
        nombre="Consulta segura SDM630 (.get)",
        iteraciones=iteraciones,
        wall_ms=round(wall_ms, 3),
        cpu_ms=round(cpu_ms, 3),
    )


def ejecutar_suite_benchmark(
    iteraciones: int = ITERACIONES_DEFECTO,
) -> dict[str, float | ResultadoBenchmark]:
    """Ejecuta todas las pruebas de CPU y muestra un resumen tabular."""
    base = medir_control_base(iteraciones)
    opt = medir_control_optimizado(iteraciones)
    sdm = medir_consulta_sdm630(iteraciones)

    mejora_wall_pct = ((base.wall_ms - opt.wall_ms) / base.wall_ms) * 100.0
    mejora_cpu_pct = (
        ((base.cpu_ms - opt.cpu_ms) / base.cpu_ms) * 100.0
        if base.cpu_ms > 0
        else 0.0
    )
    aceleracion = base.wall_ms / opt.wall_ms if opt.wall_ms > 0 else 0.0

    print("\n=== BENCHMARK DE MARCAS DE TIEMPO DE CPU ===")
    print(f"Iteraciones por prueba: {iteraciones:,}")
    print("-" * 74)
    print(
        f"{'Prueba':<38} | {'Wall (ms)':>12} | {'CPU (ms)':>12}"
    )
    print("-" * 74)
    for res in (base, opt, sdm):
        print(
            f"{res.nombre:<38} | {res.wall_ms:>12.3f} | "
            f"{res.cpu_ms:>12.3f}"
        )
    print("-" * 74)
    print(f"Reduccion tiempo reloj : {mejora_wall_pct:.2f}%")
    print(f"Reduccion tiempo CPU   : {mejora_cpu_pct:.2f}%")
    print(f"Factor de aceleracion  : {aceleracion:.2f}x")

    return {
        "base": base,
        "optimizada": opt,
        "sdm630": sdm,
        "mejora_wall_pct": round(mejora_wall_pct, 2),
        "mejora_cpu_pct": round(mejora_cpu_pct, 2),
        "aceleracion": round(aceleracion, 2),
    }


if __name__ == "__main__":
    ejecutar_suite_benchmark()
