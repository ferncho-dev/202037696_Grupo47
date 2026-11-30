# Artículo de Sustentación Técnica (Borrador listo para Páginas 4, 5 y 6)

> **Instrucciones de maquetación para el PDF (`202037696_Grupo47_Tarea5.pdf`):**
> - **Página 1:** Portada institucional UNAD (Grupo 47, integrantes activos, tutor Geovanny Alberto Catamuscay Medina, fecha).
> - **Página 2:** Captura de pantalla del foro (asignación de roles + enlace al repositorio `202037696_Grupo47`) y debajo la captura de GitHub `Insights / Contributors`.
> - **Página 3:** Cuadro comparativo PEP 8 de dos columnas (tomar de `docs/auditoria_pep8.md` en fuente monoespaciada).
> - **Página 4:** Sección I y II del Artículo en plantilla de **dos columnas** (Resumen, Introducción, Metodología ABR).
> - **Página 5:** Sección III y IV del Artículo en **dos columnas** (Resultados y Discusión con métricas CPU, Conclusiones) + **Párrafo reflexivo DUA** (máximo 7 renglones).
> - **Página 6:** Captura de la **coevaluación cruzada intergrupal** (máximo 5 renglones) + **Referencias APA 7.ª edición**.

---

## TÍTULO DEL ARTÍCULO
**Integración Modular, Normalización PEP 8 y Optimización de CPU en un Sistema Interpretado de Control de Presión y Monitoreo Modbus**

**Autores:** Fernando Tafurt Pinto, John Vairon Toro, Juan Camilo Murillo, Jhonn Enrique Santacruz     
**Programa:** Ingeniería Electrónica y telecomunicaciones — ECBTI, Universidad Nacional Abierta y a Distancia (UNAD)  
**Curso:** Lenguajes Interpretados (202037696) — Grupo 47  

---

## [PÁGINA 4 — DOS COLUMNAS]

### Resumen
Este artículo presenta la consolidación técnica de un sistema modular en Python orientado a la automatización industrial, desarrollado colaborativamente bajo la metodología de Aprendizaje Basado en Retos (ABR). La solución integra un lazo acotado de control de presión en redes de gas natural modelado sobre el transductor Telemecanique XMLP010BC71F y un módulo de consulta segura de registros Modbus IEEE 754 para el analizador trifásico Eastron SDM630. Mediante control de versiones en GitHub, auditoría estricta de estilo PEP 8 (límite de 79 caracteres por línea y nomenclatura homogénea) y pruebas unitarias automatizadas, se unificó el software y se contrastó su rendimiento computacional con marcas de tiempo de CPU (`time.perf_counter` y `time.process_time`). Los resultados evidencian una reducción del 78,57 % en tiempo de CPU y una aceleración de 4,50x en el bucle de control, garantizando respuestas determinísticas y accesibles para entornos industriales.

**Palabras clave:** Python, PEP 8, optimización de CPU, control de presión, Modbus SDM630, Aprendizaje Basado en Retos.

### I. Introducción
En plantas industriales modernas, la supervisión de variables físicas críticas —como la presión en líneas de gas natural y los parámetros eléctricos trifásicos— exige software interpretable que combine legibilidad, trazabilidad y baja latencia de ejecución. Sin embargo, cuando los módulos de control y adquisición de datos se desarrollan de forma aislada, suelen presentar inconsistencias sintácticas, manejo inseguro de excepciones y sobrecarga de memoria en ciclos repetitivos.

El reto industrial abordado por el Grupo 47 consiste en unificar en un sistema cohesivo dos subsistemas críticos: (1) la dosificación y protección de presión con prioridad de parada de emergencia a 6,0 bar para el transductor XMLP010BC71F (rango 0–10 bar), y (2) la consulta estructurada de registros Modbus función 04 (voltaje L1 en `0x00`, corriente L1 en `0x06` y frecuencia en `0x46`, formato `Float32`) del medidor Eastron SDM630. El objetivo técnico es demostrar que la integración en GitHub, la normalización bajo PEP 8 y la optimización de CPU elevan la confiabilidad y mantenibilidad del software de planta.

### II. Metodología (Aprendizaje Basado en Retos — ABR)
El proyecto se estructuró bajo el enfoque de Aprendizaje Basado en Retos (ABR) en cuatro fases secuenciales:

1. **Integración modular en GitHub (`202037696_Grupo47`):** Se definió una arquitectura por paquetes (`src/`, `tests/`, `docs/` y `main.py`). Cada integrante sincronizó sus aportes mediante flujo Git (`git clone`, `git add`, `git commit`, `git push`), asegurando trazabilidad auditable en la gráfica de *Contributors*.
2. **Normalización cohesiva bajo PEP 8:** Se aplicaron reglas estrictas de formato (sangría de 4 espacios, identificadores en `snake_case`, constantes en `UPPER_SNAKE_CASE` y límite máximo de 79 caracteres por línea), verificadas automáticamente mediante el linter `ruff` sin advertencias.
3. **Validación y perfilado de CPU (Google Colab / entorno local Python 3.11):** Se construyó una suite de 23 pruebas unitarias en `pytest` para comprobar fronteras críticas (1,99; 2,00; 4,50; 4,51; 5,99; 6,00 y 6,01 bar; transición 4,50 → 4,60 → 3,80 bar; y consultas seguras con `.get()`). Posteriormente, se ejecutó el módulo `src/benchmark_cpu.py` sobre 20 000 iteraciones continuas registrando marcas de tiempo de reloj y de CPU.
4. **Auditoría cruzada intergrupal:** Se evaluó la trazabilidad de *commits* y la organización estructural del repositorio de otro grupo colaborativo en el foro del curso.

---

## [PÁGINA 5 — DOS COLUMNAS]

### III. Resultados y Discusión
La ejecución de las 23 pruebas automatizadas confirmó el cumplimiento íntegro de las reglas de seguridad: la condición `presion >= 6.0` interrumpe el ciclo mediante `break` en la primera lectura crítica sin ejecutar ajustes posteriores, mientras que el mapa `POWER_SDM` gestiona direcciones inexistentes (`0x99`) sin producir `KeyError`.

Respecto a la eficiencia computacional, la Tabla 1 contrasta las marcas de tiempo obtenidas en 20 000 ejecuciones consecutivas entre la versión estructurada base (que instancia registros de auditoría por iteración) y la versión optimizada para CPU (que elimina asignaciones de objetos intermedios y resuelve umbrales en variables locales).

**Tabla 1.** *Comparativa cuantitativa de marcas de tiempo de reloj y CPU (20 000 iteraciones).*

| Módulo evaluado | Tiempo reloj (`perf_counter`) | Tiempo CPU (`process_time`) |
| :--- | ---: | ---: |
| Control de presión (base estructurada) | 219,677 ms | 218,750 ms |
| Control de presión (optimizada CPU) | 48,805 ms | 46,875 ms |
| Consulta segura SDM630 (`.get()`, O(1)) | 8,494 ms | 15,625 ms |

La optimización redujo el tiempo de reloj en **77,78 %** y el tiempo de CPU en **78,57 %**, logrando un **factor de aceleración de 4,50x**. En términos de impacto sobre la planta industrial, esta ganancia reduce la latencia del lazo de decisión de ~10,98 µs a ~2,44 µs por ciclo de diez lecturas, ampliando el margen temporal disponible frente al tiempo de respuesta del transductor XMLP010BC71F (≤ 2 ms) y disminuyendo el consumo de procesador en hardware embebido o pasarelas SCADA. A su vez, el acceso por tabla *hash* (`dict.get`) del SDM630 mantiene un costo promedio de 0,42 µs por consulta, evitando bloqueos durante el sondeo continuo.

### IV. Conclusiones
1. La consolidación modular en GitHub transformó scripts individuales en un sistema auditable, verificable mediante pruebas unitarias y con trazabilidad real de contribuciones técnicas.
2. La normalización estricta bajo PEP 8 (límite de 79 caracteres, `snake_case` y constantes explícitas) eliminó ambigüedades sintácticas y facilitó la lectura del código como una obra única de ingeniería.
3. La optimización algorítmica del bucle de control demostró una mejora de 4,50x en CPU, confirmando que en lenguajes interpretados como Python la gestión consciente de objetos y variables locales impacta directamente el desempeño en entornos industriales.

### Reflexión bajo el Marco DUA *(máximo 7 renglones)*
Desde el Diseño Universal para el Aprendizaje (DUA), la arquitectura del software integrado se diseñó para ser accesible y flexible ante operarios de planta con diversas capacidades y niveles de experiencia técnica. En lugar de exigir comandos rígidos o códigos hexadecimales memorizados, el sistema acepta múltiples formatos de entrada (`0x06`, `6`, `0X06` o alias claros como `corriente l1`), emplea identificadores descriptivos en español y entrega mensajes estructurados con unidades físicas explícitas (`bar`, `V`, `A`, `Hz`). Asimismo, el menú unificado y el control seguro de errores mediante `.get()` reducen la carga cognitiva, previenen fallos abruptos y promueven una operación industrial inclusiva y segura.

---

## [PÁGINA 6 — COEVALUACIÓN INTERGRUPAL Y REFERENCIAS APA 7]

### Plantilla guía para la Réplica Técnica Intergrupal *(máximo 5 renglones — ajustar al revisar el repo del otro grupo en el foro)*
> *Ejemplo orientativo (personalizar con los hallazgos reales del repositorio del otro grupo):*  
> Cordial saludo, compañeros del Grupo XX. Al auditar su repositorio en GitHub destaco la estructura modular y la trazabilidad de los *commits* en `Insights / Contributors`, lo que evidencia trabajo colaborativo real. Como mejora técnica bajo PEP 8, sugiero ajustar las líneas que superan los 79 caracteres en el módulo de control y encapsular las consultas de diccionarios con `.get()` para reforzar la tolerancia a fallos.

### Referencias (Norma APA 7.ª edición)

- Downey, A. B. (2024). *Think Python* (3.ª ed.). O'Reilly Media. https://allendowney.github.io/ThinkPython/
- Eastron. (2022, abril). *SDM630 series (100 A) datasheet* [Ficha técnica]. https://www.eastroneurope.com/images/uploads/products/cad-drawings/SDM630_series_Datasheet_May22.pdf
- Eastron. (s. f.). *SDM630Modbus smart meter: Modbus protocol implementation V1.8* [Documento técnico]. https://eastroneurope.com/images/uploads/products/protocol/SDM630_MODBUS_Protocol.pdf
- Institute of Electrical and Electronics Engineers. (2019). *IEEE standard for floating-point arithmetic* (IEEE Std 754-2019). https://doi.org/10.1109/IEEESTD.2019.8766229
- Python Software Foundation. (s. f.). *PEP 8 – Style guide for Python code*. Python Enhancement Proposals. https://peps.python.org/pep-0008/
- Python Software Foundation. (s. f.). *time — Time access and conversions*. Python 3 documentation. https://docs.python.org/3/library/time.html
- Telemecanique Sensors. (2024, 30 de julio). *XMLP010BC71F: Product data sheet* [Ficha técnica]. https://downloads.telemecaniquesensors.com/dam/datasheets/en/XMLP010BC71F_EN.pdf
- Universidad Nacional Abierta y a Distancia. (2026). *Guía de aprendizaje – Tarea 5: Proyecto en GitHub y Artículo de Sustentación* [Curso Lenguajes Interpretados, código 202037696]. UNAD.
