# Documentación del Proyecto: Emotional-monitor

Este documento describe el funcionamiento de los principales scripts y utilidades del proyecto, su propósito, cómo interactúan entre sí y cómo ejecutarlos.

## Estructura del Proyecto (resumen)

- `src/scripts/simulate_data.py`: Script unificado para simular tanto registros de usuarios como encuestas. Crea datos de ejemplo en `data/users_sample.csv` y `data/surveys_sample.csv`.
- `src/scripts/storage.py`: Funciones utilitarias para leer y escribir archivos CSV (`append_row`, `read_csv`).
- `src/scripts/utils.py`: Funciones auxiliares como `gen_id`, `now_iso`, `score_to_risk`.
- `scripts/generate_plot.py`: Utilidad que genera un histograma (seaborn/matplotlib) a partir de `data/surveys_sample.csv` y guarda la imagen en `src/webapp/static/plots/`.
- `src/webapp/app.py`: Aplicación Flask que expone la UI (routes: `/`, `/register`, `/survey`, `/dashboard`, `/recommendations`).
- `src/webapp/templates/`: Plantillas HTML usadas por Flask (`dashboard.html`, `survey.html`, `register.html`, `recommendations.html`, `home.html`).
- `src/webapp/static/`: Activos estáticos organizados en subdirectorios:
  - `css/`: Estilos personalizados y Bootstrap
  - `img/`: Imágenes SVG e ilustraciones médicas
  - `plots/`: Gráficos generados para el dashboard
  - `js/`: Scripts del lado del cliente
- `data/`: CSVs con datos (`users_sample.csv`, `surveys_sample.csv`).

---

## Utilidades y scripts (detalle)

### `src/scripts/simulate_registration.py`
**Propósito:**
- Crear usuarios de ejemplo y agregarlos a `data/users_sample.csv`.

**Funcionamiento:**
- Genera IDs únicos por usuario mediante `gen_id`.
- Crea filas con campos: `user_id`, `first_name`, `last_name`, `birthdate`, `gender`, `location`, `consent`, `profile_tags`, `created_at`.
- Usa `append_row` (desde `storage.py`) para persistir cada usuario en el CSV.

**Ejecución:**
```powershell
python src/scripts/simulate_registration.py
```

**Notas:**
- Pensado para poblar rápidamente el dataset de usuarios durante pruebas.

---

### `src/scripts/surveys.py`
**Propósito:**
- Generar encuestas de ejemplo para cada usuario y evaluar su riesgo.

**Funcionamiento:**
- Lee usuarios con `read_csv`. Por cada usuario, simula respuestas, calcula `total_score` y determina `risk_flag` con `score_to_risk`.
- Añade metadatos (survey_id, user_id, timestamp) y persiste la fila en `data/surveys_sample.csv`.

**Ejecución:**
```powershell
python src/scripts/surveys.py
```

**Notas:**
- Si no hay usuarios, el script finaliza mostrando un mensaje informativo.

---

### `scripts/generate_plot.py`  (nueva utilidad)
**Propósito:**
- Generar un histograma de la distribución de puntajes (`total_score`) usando `seaborn`/`matplotlib` y guardarlo como imagen PNG en `src/webapp/static/plots/`.

**Funcionamiento:**
- Lee `data/surveys_sample.csv` con `pandas`.
- Extrae la columna `total_score`, crea un histograma con `seaborn.histplot` y guarda la figura en `src/webapp/static/plots/scores_hist.png`.

**Ejecución:**
```powershell
python scripts/generate_plot.py
```

**Salida:**
- `src/webapp/static/plots/scores_hist.png` — imagen lista para mostrarse en el dashboard.

**Uso práctico:**
- Útil si prefieres pre-generar el histograma (por ejemplo, para ver la imagen en entornos sin seaborn en el servidor web). También el backend puede ejecutar el código de generación al renderizar el `dashboard` para regenerar la imagen on-demand.

---

### `src/scripts/storage.py`
**Propósito:**
- Proveer operaciones seguras y reusables para CSV: `append_row(path, row, fieldnames)` y `read_csv(path)`.

**Funcionamiento:**
- `append_row` abre el CSV en modo append y escribe la fila (crea cabecera si no existe).
- `read_csv` devuelve una lista de diccionarios (cada fila como dict) o una lista vacía si el archivo no existe.

**Notas:**
- Estas funciones son el contrato entre los scripts CLI y la aplicación web.

---

### `src/scripts/utils.py`
**Propósito:**
- Funciones auxiliares comunes a varios scripts y al webapp.

**Funciones clave:**
- `gen_id(prefix)`: crea un identificador único (por ejemplo `usr_...` o `svy_...`).
- `now_iso()`: timestamp ISO para `created_at` y `timestamp` de encuestas.
- `score_to_risk(score)`: mapea un `total_score` a una etiqueta de riesgo (p. ej. `ALTO`, `MEDIO`, `BAJO`).

**Notas:**
- Si cambias la lógica de `score_to_risk`, actualiza cualquier visualización o badge que dependa de estas etiquetas.

---

### `src/webapp/app.py` (Flask)
**Propósito:**
- Exponer la interfaz web: registro, encuestas, dashboard y recomendaciones.

**Rutas importantes:**
- `/` o `/home`: página inicial.
- `/register`: formulario de registro que añade usuarios a `data/users_sample.csv`.
- `/survey`: formulario para completar una encuesta; persiste en `data/surveys_sample.csv`.
- `/dashboard`: lee `surveys_sample.csv` y genera `scores`, `risks` y un `summary` con `pandas`. También intenta crear/usar la imagen generada por `scripts/generate_plot.py` (si está disponible) y pasa los datos a la plantilla `dashboard.html`.
- `/recommendations/<risk_flag>`: muestra recomendaciones según la etiqueta de riesgo.

**Notas de despliegue:**
- Asegúrate de que `data/` existe y es escribible por el proceso que ejecuta Flask.
- Si tu entorno no tiene `pandas`/`seaborn` instalados, la generación del `summary` o del histograma fallará; en ese caso, puedes ejecutar `scripts/generate_plot.py` en una máquina con las dependencias y subir la imagen a `src/webapp/static/plots/`.

---

### Plantillas (`src/webapp/templates/`)
- `dashboard.html`: Panel con resumen estadístico, histograma (imagen estática), Chart.js para barras y pie charts, tabla con encuestas y botones a recomendaciones. Usa Bootstrap para layout y badges.
- `survey.html`: Formulario de encuesta (Bootstrap). Envía datos a la ruta `/survey`.
- `register.html`: Formulario de registro (Bootstrap).
- `recommendations.html`: Página que muestra recomendaciones según el nivel de riesgo.

---

## Flujo de uso recomendado (actualizado)
1. (Opcional) Crear/activar entorno virtual e instalar dependencias:
```powershell
python -m venv entorno
.\entorno\Scripts\Activate.ps1
pip install -r requirements.txt
```
2. Poblar usuarios de ejemplo (opcional):
```powershell
python src/scripts/simulate_registration.py
```
3. Generar encuestas de ejemplo:
```powershell
python src/scripts/surveys.py
```
4. (Opcional) Generar histograma estático:
```powershell
python scripts/generate_plot.py
```
5. Ejecutar la plataforma web:
```powershell
python src/webapp/app.py
```
6. Abrir `http://127.0.0.1:5000/dashboard` para ver visualizaciones.

---

## Interfaz de Usuario (UI)

### Página Principal (`home.html`)
**Características actualizadas:**
- Diseño moderno con gradientes y animaciones suaves
- Imagen médica SVG animada (`medical_symbol.svg`)
- Sistema de color actualizado con variables CSS
- Sección hero con llamadas a la acción claras
- Tarjetas informativas con efectos hover
- Badges informativos con iconos
- Diseño completamente responsive

### Sistema de Diseño (`custom.css`)
**Variables de diseño:**
```css
:root {
    --primary: #2563eb;
    --primary-light: #60a5fa;
    --primary-dark: #1e40af;
    --muted: #64748b;
    --success: #059669;
    --danger: #dc2626;
    --heading: #0f172a;
    --text: #334155;
    --surface: #ffffff;
    --surface-hover: #f8fafc;
}
```

**Componentes estilizados:**
- Hero section con gradiente suave
- Tarjetas con animaciones y sombras
- Botones con estados hover mejorados
- Badges con fondos sutiles
- Sistema tipográfico consistente
- Soporte para modo de alto contraste
- Optimizaciones para reducción de movimiento

### Iconografía y Recursos Visuales
- `medical_symbol.svg`: Ilustración principal con elementos médicos
  - Cruz médica en azul
  - Latido cardíaco animado
  - Círculo de fondo con gradiente
- Iconos Bootstrap integrados
- Sistema de imágenes optimizado

## Recomendaciones y notas finales
- Centralizar estilos: sistema de diseño implementado en `custom.css`
- Optimización de imágenes: uso de SVG para mejor escalabilidad
- Accesibilidad: soporte para preferencias de usuario
- Rendimiento: carga diferida de recursos pesados
- Mantenimiento: documentación actualizada de componentes UI

---

**Autor:**
Equipo Emotional-monitor
Última actualización: 28/10/2025

### Cambios Recientes
- Actualización completa de la interfaz principal
- Implementación de sistema de diseño moderno
- Mejora de accesibilidad y rendimiento
- Optimización de recursos estáticos
- Documentación actualizada
