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
       .\venv\Scripts\Activate.ps1
       ```
    - En CMD:
       ```cmd
       .\venv\Scripts\activate.bat
       ```
    - En Linux/Mac:
       ```bash
       source venv/bin/activate
       ```

2. **Instalar dependencias**
   ```powershell
   pip install -r requirements.txt
   ```

### Dependencias mínimas (ejemplo de `requirements.txt`)

Si aún no tienes un `requirements.txt`, crea uno con al menos las dependencias mínimas usadas en el proyecto. Ejemplo:

```text
numpy==2.3.4
Flask==3.1.2
# Añade aquí otras dependencias opcionales: pandas, matplotlib, seaborn, etc.
```

Luego instala con:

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

- `venv/` : Entorno virtual de Python (no se sube al repositorio)
- `src/scripts/` : Scripts principales
- `data/` : Archivos CSV de ejemplo
- `tests/` : Pruebas unitarias
- `requirements.txt` : Dependencias del proyecto
- `.gitignore` : Archivos y carpetas excluidas del repositorio

## Utilidades rápidas

El repositorio contiene varios scripts de utilidad que facilitan pruebas y generación de artefactos visuales:

- `python src/scripts/simulate_registration.py` — Pobla `data/users_sample.csv` con usuarios de ejemplo.
- `python src/scripts/surveys.py` — Genera encuestas de ejemplo en `data/surveys_sample.csv`.
- `python scripts/generate_plot.py` — Lee `data/surveys_sample.csv` y genera un histograma PNG (`src/webapp/static/plots/scores_hist.png`) usando `pandas` + `seaborn`/`matplotlib`. Útil para pre-generar la imagen mostrada en el dashboard.

Consejo: si tu entorno de despliegue no tiene `seaborn`/`matplotlib`, puedes ejecutar `generate_plot.py` en un equipo que sí las tenga y copiar la imagen en `src/webapp/static/plots/`.
