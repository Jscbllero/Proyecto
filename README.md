# Validación de requisitos

Esta plataforma cumple con los siguientes puntos solicitados:

1. **Simulan el registro de usuarios:**
   - Puedes registrar usuarios desde el formulario web (`/register`) o usando el script `simulate_registration.py`.
   - Los datos de usuarios se almacenan en `data/users_sample.csv`.

2. **Permiten cargar encuestas básicas de estado emocional:**
   - Los usuarios pueden responder encuestas desde el frontend web (`/survey`) o mediante el script `surveys.py`.
   - Las encuestas incluyen preguntas sobre estado de ánimo y hábitos.
   - Los resultados se almacenan en `data/surveys_sample.csv`.

3. **Manejan archivos (.csv) para almacenar datos localmente:**
   - Toda la información de usuarios y encuestas se guarda en archivos CSV dentro de la carpeta `data/`.

Puedes consultar y visualizar estos datos desde el panel web (`/dashboard`).

# Plataforma Monitoreo - Prototipo (Entrega 2)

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


3. **Ejecutar la plataforma web**
   ```powershell
   python src/webapp/app.py
   ```
   Luego abre tu navegador en [http://127.0.0.1:5000](http://127.0.0.1:5000)

4. **Ejecutar scripts de ejemplo (opcional)**
   ```powershell
   python src/scripts/simulate_registration.py
   python src/scripts/surveys.py
   ```

5. **Ejecutar tests**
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
