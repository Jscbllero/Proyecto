# Plataforma Monitoreo - Prototipo (Entrega 2)

Descripción
===========

Prototipo para monitorear estado emocional de jóvenes. Incluye:
- Scripts Python para simular registros y encuestas
- Almacenamiento local en CSV
- Tests básicos
- Entorno virtual integrado en la carpeta `entorno/`

Cómo ejecutar (local)
=====================

## Cómo ejecutar el proyecto

1. **Activar entorno virtual**
   - En Windows PowerShell:
     ```powershell
     .\entorno\Scripts\Activate.ps1
     ```
   - En CMD:
     ```cmd
     .\entorno\Scripts\activate.bat
     ```
   - En Linux/Mac:
     ```bash
     source entorno/bin/activate
     ```

2. **Instalar dependencias**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Ejecutar scripts de ejemplo**
   ```powershell
   python src/scripts/simulate_registration.py
   python src/scripts/surveys.py
   ```

4. **Ejecutar tests**
   ```powershell
   pytest -q
   ```

## Estructura del proyecto

- `entorno/` : Entorno virtual de Python (no se sube al repositorio)
- `src/scripts/` : Scripts principales
- `data/` : Archivos CSV de ejemplo
- `tests/` : Pruebas unitarias
- `requirements.txt` : Dependencias del proyecto
- `.gitignore` : Archivos y carpetas excluidas del repositorio
