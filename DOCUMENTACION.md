# Documentación del Proyecto: Emotional-monitor

Este documento describe el funcionamiento de los principales scripts del proyecto, su propósito y cómo interactúan entre sí.

## Estructura del Proyecto

- `src/scripts/simulate_registration.py`: Simula el registro de usuarios y los almacena en un archivo CSV.
- `src/scripts/surveys.py`: Simula encuestas para todos los usuarios registrados y evalúa el riesgo.
- `src/scripts/storage.py`: Funciones utilitarias para leer y escribir archivos CSV.
- `src/scripts/utils.py`: Funciones auxiliares como generación de IDs, obtención de fecha/hora y evaluación de riesgo.
- `data/users_sample.csv`: Archivo donde se almacenan los usuarios simulados.
- `data/surveys_sample.csv`: Archivo donde se almacenan las encuestas simuladas.

---

## 1. `simulate_registration.py`

**Propósito:**
Simula el registro de usuarios y guarda la información en `users_sample.csv`.

**Funcionamiento:**
- Genera un ID único para cada usuario.
- Registra nombre, apellido, fecha de nacimiento, género, ubicación, consentimiento y etiquetas de perfil.
- Llama a la función `append_row` para guardar cada usuario en el archivo CSV.

**Uso:**
Ejecutar el script para poblar el archivo de usuarios:
```bash
python src/scripts/simulate_registration.py
```

---

## 2. `surveys.py`

**Propósito:**
Simula la realización de encuestas para todos los usuarios registrados y almacena los resultados en `surveys_sample.csv`.

**Funcionamiento:**
- Lee los usuarios desde `users_sample.csv` usando `read_csv`.
- Si no hay usuarios, muestra un mensaje y termina.
- Para cada usuario:
  - Simula respuestas a 4 preguntas (valores fijos en el ejemplo).
  - Calcula el puntaje total.
  - Evalúa el riesgo usando `score_to_risk`.
  - Genera un ID único de encuesta y marca de tiempo.
  - Guarda la encuesta en el archivo CSV usando `append_row`.

**Uso:**
Ejecutar el script para poblar el archivo de encuestas:
```bash
python src/scripts/surveys.py
```

---

## 3. `storage.py`

**Propósito:**
Provee funciones para manipular archivos CSV:
- `append_row`: Agrega una fila a un archivo CSV.
- `read_csv`: Lee todas las filas de un archivo CSV y las retorna como una lista de diccionarios.

---

## 4. `utils.py`

**Propósito:**
Funciones auxiliares:
- `gen_id(prefijo)`: Genera un identificador único con el prefijo dado.
- `now_iso()`: Devuelve la fecha y hora actual en formato ISO.
- `score_to_risk(score)`: Evalúa el nivel de riesgo según el puntaje de la encuesta.

---

## Flujo de uso recomendado
1. Ejecutar `simulate_registration.py` para crear usuarios de ejemplo.
2. Ejecutar `surveys.py` para simular encuestas para esos usuarios.
3. Consultar los archivos CSV en la carpeta `data/` para ver los resultados.

---

## Notas adicionales
- Ambos scripts están preparados para ejecutarse desde la raíz del proyecto.
- Si se agregan nuevas preguntas o campos, se deben actualizar los scripts y los archivos CSV correspondientes.
- El código está modularizado para facilitar su mantenimiento y extensión.

---

**Autor:**
Equipo Emotional-monitor
Fecha de documentación: 23/09/2025
