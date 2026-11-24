"""Punto de entrada unificado del sistema industrial (Grupo 47).

Integra los modulos de control de presion (Tarea 2), mapeo seguro de
registros Modbus SDM630 (Tarea 3) y evaluacion de eficiencia CPU
(Tarea 4 / Tarea 5) bajo estandar PEP 8 y criterios de accesibilidad
DUA para operarios de planta.
"""

from src.benchmark_cpu import ejecutar_suite_benchmark
from src.control_presion import simular_presion
from src.registros_sdm630 import ejecutar_consulta_interactiva


def mostrar_menu() -> None:
    """Despliega el menu principal con etiquetas claras (enfoque DUA)."""
    print("\n====================================================")
    print("  SISTEMA INTEGRADO DE MONITOREO Y CONTROL - G47")
    print("  Curso: Lenguajes Interpretados (202037696 - UNAD)")
    print("====================================================")
    print("1. Simular control de presion (XMLP010BC71F - Nominal)")
    print("2. Simular parada de emergencia (presion inicial 6.0 bar)")
    print("3. Consultar registros Modbus (Eastron SDM630)")
    print("4. Ejecutar benchmark de marcas de tiempo de CPU")
    print("5. Salir")


def main() -> None:
    """Controla el ciclo interactivo del sistema integrado."""
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opcion (1-5): ").strip()

        if opcion == "1":
            print("\n--- Simulacion Nominal (presion inicial: 1.0 bar) ---")
            simular_presion(presion_inicial=1.0, modo_verbose=True)
        elif opcion == "2":
            print("\n--- Simulacion Critica (presion inicial: 6.0 bar) ---")
            simular_presion(presion_inicial=6.0, modo_verbose=True)
        elif opcion == "3":
            print("\n--- Consulta Segura de Registros SDM630 ---")
            ejecutar_consulta_interactiva()
        elif opcion == "4":
            ejecutar_suite_benchmark()
        elif opcion == "5":
            print("Sistema finalizado correctamente.")
            break
        else:
            print("Opcion no valida. Ingrese un numero entre 1 y 5.")


if __name__ == "__main__":
    main()
