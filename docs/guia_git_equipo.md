# Guía de Git y Trazabilidad en GitHub (`202037696_Grupo47`)

Este repositorio local ya está inicializado con un historial limpio de *commits*. Sigue estos pasos para publicarlo en GitHub y permitir que tus compañeros del Grupo 47 sumen sus aportes y aparezcan en **Insights → Contributors**.

## 1. Crear el repositorio público en GitHub (Líder de Integración)

1. Ingresa a GitHub y crea un repositorio **público** con el nombre exacto:
   `202037696_Grupo47`
2. **No** marques "Add a README file" ni ".gitignore" (ya están creados localmente).
3. Copia la URL del repositorio (ejemplo: `https://github.com/TU_USUARIO/202037696_Grupo47.git`).

## 2. Conectar este repositorio local y subirlo

Ejecuta en PowerShell dentro de `d:\LENGUAJES INTERPRETADOS\202037696_Grupo47`:

```powershell
git remote add origin https://github.com/TU_USUARIO/202037696_Grupo47.git
git branch -M main
git push -u origin main
```

## 3. Invitar a los compañeros del Grupo 47

En GitHub ve a **Settings → Collaborators → Add people** y agrega los usuarios de GitHub de los integrantes activos del Grupo 47 para que puedan hacer `git push` (o crear ramas y Pull Requests) y quedar registrados en la gráfica **Insights → Contributors**.

## 4. Flujo recomendado para los demás integrantes

Cada compañero debe ejecutar:

```bash
git clone https://github.com/TU_USUARIO/202037696_Grupo47.git
cd 202037696_Grupo47
git checkout -b feat/modulo-companero
# Agregar su script de Tarea 2 / Tarea 3 en src/ y sus pruebas en tests/
ruff check .
pytest -v
git add .
git commit -m "feat: integrar modulo de control y diccionario del integrante"
git push -u origin feat/modulo-companero
```

Luego abren un **Pull Request** hacia `main` para que el Líder de Integración y el Auditor PEP 8 revisen y fusionen sin conflictos.
