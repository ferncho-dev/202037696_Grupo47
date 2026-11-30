# 202037696_Grupo47 — Sistema Integrado de Control y Monitoreo Industrial

Repositorio colaborativo de la **Tarea 5 – Proyecto en GitHub y Artículo de Sustentación Técnica** del curso **Lenguajes Interpretados (202037696)**, Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI) — **UNAD**.

## 1. Descripción del Proyecto

Este proyecto consolida los módulos desarrollados a lo largo del periodo académico bajo la metodología de **Aprendizaje Basado en Retos (ABR)** en una arquitectura modular en Python, normalizada estrictamente bajo el estándar **PEP 8** (indentación de 4 espacios, nomenclatura `snake_case`, constantes en `UPPER_SNAKE_CASE` y máximo **79 caracteres por línea**) e incorporando criterios de accesibilidad **DUA** para operarios de planta:

- **Módulo de Control de Presión (`src/control_presion.py` — Tarea 2, Escenario 2):** Simulación acotada de dosificación de presión en una red de gas natural modelada sobre el transductor **Telemecanique XMLP010BC71F** (rango 0–10 bar), con prioridad absoluta de parada de emergencia (`p >= 6.0 bar`).
- **Módulo de Mapeo de Registros Modbus (`src/registros_sdm630.py` — Tarea 3, Escenario 4):** Diccionario anidado del analizador de redes trifásicas **Eastron SDM630** (`0x00`, `0x06`, `0x46` en formato IEEE 754 `Float32`), consulta segura con `.get()`, normalización flexible de entradas y límite de intentos.
- **Módulo de Benchmarking de CPU (`src/benchmark_cpu.py` — Tarea 4 / Tarea 5):** Medición cuantitativa de tiempo de reloj (`time.perf_counter`) y tiempo de CPU (`time.process_time`) contrastando la implementación estructurada base frente a la versión optimizada.

## 2. Estructura del Repositorio

```text
202037696_Grupo47/
├── main.py                        # Menú interactivo unificado (enfoque DUA)
├── pyproject.toml                 # Configuración de Ruff (PEP 8, <=79 chars) y Pytest
├── src/
│   ├── __init__.py
│   ├── control_presion.py         # Módulo Tarea 2 (XMLP010BC71F)
│   ├── registros_sdm630.py        # Módulo Tarea 3 (Eastron SDM630)
│   └── benchmark_cpu.py           # Evaluación de marcas de tiempo de CPU
├── tests/
│   ├── __init__.py
│   ├── test_control_presion.py    # Pruebas de fronteras y equivalencia CPU
│   └── test_registros_sdm630.py   # Pruebas de diccionario y consulta segura
└── docs/
    ├── auditoria_pep8.md          # Cuadro comparativo Antes vs. Después (Página 3)
    ├── borrador_articulo_tarea5.md# Artículo de Sustentación Técnica (Páginas 4–6)
    └── guia_git_equipo.md         # Flujo de trabajo Git y trazabilidad de commits
```

## 3. Roles Técnicos del Grupo 47

| Rol Técnico | Integrante | Usuario GitHub | Responsabilidad Principal |
| :--- | :--- | :--- | :--- |
| **Líder de Integración** | Fernando Tafurt Pinto | [`@ferncho-dev`](https://github.com/ferncho-dev) | Creación del repo `202037696_Grupo47`, gestión de ramas, resolución de conflictos y consolidación. |
| **Auditor PEP 8** | John Vairon Toro Carlosama | [`@jhon4carlosama-ux`](https://github.com/jhon4carlosama-ux) | Verificación de indentación (4 espacios), `snake_case`, límite de 79 caracteres y homogeneidad. |
| **Redactor Técnico** | Juan Camilo Murillo Idárraga | [`@juancamilomurilloidarraga`](https://github.com/juancamilomurilloidarraga) | Redacción del Artículo de Sustentación Técnica (ABR, métricas CPU, impacto industrial y DUA). |
| **Revisor de Calidad** | Jhonn Enrique Santacruz Guerrero | [`@jonnsonex`](https://github.com/jonnsonex) | Ejecución de pruebas `pytest`, auditoría cruzada intergrupal y revisión de citas APA 7.ª ed. |

## 4. Ejecución y Verificación Local

Requiere **Python 3.10+**.

```bash
# Ejecutar el sistema integrado interactivo
python main.py

# Ejecutar únicamente el benchmark de CPU
python -m src.benchmark_cpu

# Verificar cumplimiento estricto de PEP 8 (máximo 79 caracteres)
ruff check .

# Ejecutar la suite de pruebas unitarias (23 pruebas)
pytest -v
```

## 5. Resultados de Eficiencia de CPU (20 000 iteraciones)

| Módulo / Prueba | Tiempo Reloj (ms) | Tiempo CPU (ms) |
| :--- | ---: | ---: |
| Control presión (base estructurada) | 219.677 | 218.750 |
| Control presión (optimizada CPU) | 48.805 | 46.875 |
| Consulta segura SDM630 (`.get`) | 8.494 | 15.625 |

- **Reducción de tiempo de reloj:** `77.78%`
- **Reducción de tiempo de CPU:** `78.57%`
- **Factor de aceleración:** `4.50x`
