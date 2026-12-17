# Datos

## Origen

- **Competición:** [Spaceship Titanic](https://www.kaggle.com/competitions/spaceship-titanic) (Kaggle)
- **Licencia / uso:** datos publicados por Kaggle para la competición. Uso académico dentro de esta actividad; no redistribuir fuera del repositorio del equipo.

## Contenido

| Archivo | Filas | Columnas | Descripción | ¿Se usa en el proyecto? |
|---|---|---|---|---|
| `raw/train.csv` | 8.693 | 14 | Pasajeros con la etiqueta `Transported` (variable objetivo). | **Sí. Es el único archivo que necesita el proyecto.** |
| `raw/test.csv` | 4.277 | 13 | Pasajeros sin etiqueta. | No. Reservado solo para el extra opcional de Kaggle. |
| `raw/sample_submission.csv` | 4.277 | 2 | Ejemplo del formato de entrega para Kaggle. | No. Solo para el extra opcional. |

**Decisión del equipo:** el proyecto se desarrolla **íntegramente con `train.csv`**. Con él se hace el EDA, se entrena, se valida (split interno estratificado o validación cruzada) y se evalúa. `test.csv` no se usa en el flujo obligatorio: solo serviría si al final se decide participar en el leaderboard de Kaggle (extra opcional valorado en el enunciado).

`data/processed/` está reservado para las salidas de la **Fase c (Persona 2)**. No se debe editar `data/raw/`: los datos originales son de solo lectura para el análisis.

## Cómo obtenerlos de nuevo

Opción A (navegador): entrar en la competición → aceptar las reglas en la pestaña **Rules** → pestaña **Data** → descargar `train.csv` (y, solo si se va a hacer el extra de Kaggle, `test.csv` y `sample_submission.csv`) y colocarlos en `data/raw/`.

Opción B (API de Kaggle):

```powershell
pip install kaggle
# Guardar el token en C:\Users\<usuario>\.kaggle\kaggle.json
kaggle competitions download -c spaceship-titanic -p data/raw
# Descomprimir el .zip dentro de data/raw/
```

> Los CSV ocupan ~1,2 MB en total, por lo que se incluyen en el repositorio para garantizar la reproducibilidad. Aun así, `data/README.md` documenta su origen y cómo recuperarlos.
