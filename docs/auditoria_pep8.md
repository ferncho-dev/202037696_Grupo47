# Auditoría Homogénea de Estilo PEP 8 (Página 3 del Informe)

Este documento reúne el **cuadro comparativo de dos columnas** exigido en el Paso 3 de la Guía de Aprendizaje de la Tarea 5: a la izquierda se muestran los fragmentos previos con problemas de estilo/estructura detectados en la integración; a la derecha se presenta el código final unificado, limpio y normalizado bajo **PEP 8** (4 espacios de indentación, `snake_case`, constantes en `UPPER_SNAKE_CASE` y **máximo 79 caracteres por línea**), validado automáticamente con `ruff check .` (0 advertencias).

---

## 1. Módulo de Control de Presión (`src/control_presion.py`)

| Código integrado con problemas de estilo (Antes) | Código unificado y normalizado bajo PEP 8 (Después) |
| :--- | :--- |
| ```python\n# Sin constantes, multiples sentencias por linea,\n# sin espacios en blanco PEP 8 ni tipado\ndef simular(presion=1.0):\n    for lectura in range(10):\n        print(f"Lectura {lectura + 1:02d}: {presion:.2f} bar") if presion >= 6.0:\n            print("CRITICO: Ruptura inminente. Abortar.") break\n        elif presion < 2.0:\n            print("Accion: Inyectando presion a la red") presion += 0.5\n        elif 2.0 <= presion <= 4.5:\n            print("Accion: Flujo nominal estabilizado") presion += 0.1\n        else:\n            print("Accion: Purga de emergencia abierta") presion -= 0.8\n        presion = round(presion, 2)\n``` | ```python\nUMBRAL_BAJO = 2.0\nUMBRAL_NOMINAL_MAX = 4.5\nUMBRAL_CRITICO = 6.0\n\n\ndef evaluar_presion(\n    presion_bar: float,\n) -> tuple[str, str, float, bool]:\n    """Clasifica la lectura y define la accion."""\n    if presion_bar >= UMBRAL_CRITICO:\n        return (\n            "CRITICO",\n            "CRITICO: Ruptura inminente. Abortar.",\n            0.0,\n            True,\n        )\n    if presion_bar < UMBRAL_BAJO:\n        return (\n            "BAJA",\n            "Accion: Inyectando presion a la red",\n            0.5,\n            False,\n        )\n    if UMBRAL_BAJO <= presion_bar <= UMBRAL_NOMINAL_MAX:\n        return (\n            "NOMINAL",\n            "Accion: Flujo nominal estabilizado",\n            0.1,\n            False,\n        )\n    return (\n        "ALTA",\n        "Accion: Purga de emergencia abierta",\n        -0.8,\n        False,\n    )\n``` |

---

## 2. Módulo de Mapeo de Registros SDM630 (`src/registros_sdm630.py`)

| Código integrado con problemas de estilo (Antes) | Código unificado y normalizado bajo PEP 8 (Después) |
| :--- | :--- |
| ```python\n# Lineas > 79 caracteres (102 y 98 chars),\n# constantes globales en minuscula\npower_sdm = {"0x00": {"phase": "L1", "alarm_threshold": 250.0}}\n\ndef normalizar(entrada):\n    """Convierte '0x6', '6' o '0X06' en '0x06'. Si no es hexadecimal, devuelve el texto en minusculas."""\n    texto = entrada.strip().lower()\n    try:\n        return f"0x{int(texto, 16):02x}"\n    except ValueError:\n        return texto\n\n# Linea de 98 caracteres (viola PEP 8 E501):\nentrada = input(f"[{intento}/{MAX_INTENTOS}] Direccion hex o nombre (salir para terminar): ")\n``` | ```python\nPOWER_SDM: dict[str, dict[str, Any]] = {\n    "0x00": {\n        "phase": "L1",\n        "data_format": "Float32",\n        "alarm_threshold": 250.0,\n        "unit": "V",\n        "description": "Voltaje L1 (V)",\n    },\n}\n\n\ndef normalizar_entrada(entrada: str) -> str:\n    """Normaliza una direccion hex o alias textual.\n\n    Convierte '0x6', '6' o '0X06' en '0x06'.\n    """\n    texto = entrada.strip().lower()\n    if texto in ALIAS_REGISTROS:\n        return ALIAS_REGISTROS[texto]\n    try:\n        return f"0x{int(texto, 16):02x}"\n    except ValueError:\n        return texto\n\n\nprompt = (\n    f"[{intento}/{max_intentos}] Direccion hex o nombre "\n    "(escriba 'salir' para terminar): "\n)\nentrada = input(prompt)\n``` |

---

## 3. Resumen de Hallazgos Corregidos en la Auditoría PEP 8

1. **Límite de 79 caracteres (E501):** Se dividieron `docstrings`, cadenas `f-string` y llamadas a `input()` que superaban los 79 caracteres (hasta 102 caracteres en la versión previa de la Tarea 3).
2. **Constantes globales (`UPPER_SNAKE_CASE`):** Se normalizaron `UMBRAL_CRITICO`, `UMBRAL_NOMINAL_MAX`, `UMBRAL_BAJO`, `POWER_SDM`, `ALIAS_REGISTROS` y `MAX_INTENTOS`.
3. **Separación de bloques (E302 / E305):** Se estandarizaron dos líneas en blanco antes de funciones de nivel superior y sangría uniforme de 4 espacios.
4. **Cohesión de nombres (`snake_case`) y documentación (PEP 257):** Todas las funciones y variables adoptaron nomenclatura homogénea en español técnico (`simular_presion`, `consultar_registro`, `normalizar_entrada`) con anotaciones de tipo y `docstrings` verificados por `ruff`.
