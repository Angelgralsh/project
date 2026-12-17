# Fase a · Definición del problema — Spaceship Titanic

> Persona 1 (Fases a y b, README y estructura del repositorio).

## 1. Contexto y objetivo

La actividad plantea resolver un *ML challenge* en equipo simulando un caso real de ciencia de datos. Elegimos la competición **[Spaceship Titanic (Kaggle)](https://www.kaggle.com/competitions/spaceship-titanic)**.

**Objetivo:** predecir si un pasajero fue **transportado (`Transported = True`)** a otra dimensión tras la colisión con el campo de asteroides, o si permaneció en la nave (`False`), a partir de sus datos demográficos, de cabina y de gasto a bordo.

## 2. Tipo de problema y target

- **Tipo:** aprendizaje **supervisado de clasificación binaria**.
- **Target:** `Transported` (booleano: `True` si fue transportado, `False` si no).
- **Datos:** `train.csv`. `test.csv` queda reservado para un envío posterior al challenge, tras el entrenamiento.

## 3. Decisiones basadas en el EDA

La métrica, la estrategia de validación, los supuestos, los riesgos y las decisiones sobre los datos se establecen en `notebooks/01_problema_y_eda.ipynb` **después** de la tabla o figura que los respalda, en este orden:

| Sección del notebook | Evidencia | Decisión o conclusión |
|---|---|---|
| 2. Vista general | Tabla de resumen, `describe` y salida de calidad | Calidad de los datos y cardinalidad |
| 3. Target | Tabla y figura de `Transported` | *Accuracy* principal y estratificación |
| 4. Nulos | Tabla de nulos, figura de nulos por columna y figura de nulos categóricos | Nulos categóricos → `"Unknown"` |
| 5. Numéricas | Tabla de distribución y outliers e histogramas | Mediana para nulos; `log1p` en gastos; no borrar filas |
| 6. Categóricas y cabina | Tabla de cardinalidad y figura de tasas | `Cabin` → `Deck`, `CabinNum`, `Side`; one-hot |
| 7. Edad y gasto | Tabla de medias/medianas y figura de tramos y gasto | Señal no lineal de `Age` y patrón por gasto |
| 8. Correlaciones | Tablas de correlación y mapa de calor | Relación de cada gasto con el target |
| 9. Decisiones | Tabla de handoff | Supuestos y riesgos contrastados; resumen operativo para la Fase c |

**Nota sobre variables categóricas:** se usa **one-hot** porque `HomePlanet`, `Destination`, `CryoSleep`, `VIP`, `Deck` y `Side` son nominales de baja cardinalidad (2–8 valores); así cada categoría tiene su propio efecto sin inventar un orden ni distancias con IDs numéricos. `CabinNum` se trata como numérica y las categorías raras (`Deck = T`) pueden agruparse.
