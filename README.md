# ML Challenge — Spaceship Titanic · Fases a, b y c

**Actividad:** ML Challenge en equipo (VAL_PGIA02_UA2_AA01) · **Máster en Inteligencia Artificial**  
**Challenge:** [Spaceship Titanic (Kaggle)](https://www.kaggle.com/competitions/spaceship-titanic)

Carpeta **`Proyecto/` autocontenida** con las entregas de la **Persona 1** (Fases **a y b**, README y estructura) y la **Persona 2** (Fase **c**, preprocesamiento). Incluye datos, notebook, documentación, resultados y dependencias para compartirla y ejecutarla directamente.

## 1. Reparto del equipo

| Persona | Responsabilidad | Estado |
|---|---|---|
| 1 | Fases **a y b**: definición del problema y EDA · README y estructura | **Completada** |
| 2 | Fase **c**: preprocesamiento con pipeline reproducible | **Completada** |
| 3 | Fases **d y e**: modelos, comparativa e hiperparámetros | Pendiente |
| 4 | Fases **f y g**: evaluación, errores, gráficos y conclusiones | Pendiente |

> Completar los nombres reales del equipo en el README final y en la sección 7 del informe.

## 2. Datos y problema

- **Datos:** `train.csv` (8.693 × 14) es el único archivo usado. `test.csv` queda reservado para un envío posterior al challenge, tras el entrenamiento.
- **Target:** `Transported` — 4.378 `True` (50,36 %) y 4.315 `False` (49,64 %).
- **Problema:** clasificación binaria supervisada.
- **Métrica principal:** *accuracy*; complementarias: matriz de confusión, *precision*, *recall*, *F1* y *ROC-AUC*.
- **Validación:** split interno estratificado 80/20 y validación cruzada estratificada de 5 *folds*, con `SEED = 42`.

## 3. Estructura de la carpeta

```
Proyecto/
├── README.md
├── requirements.txt                  # dependencias para reproducir
├── data/
│   ├── raw/                          # train.csv, test.csv, sample_submission.csv
│   ├── processed/                    # train_split.csv y val_split.csv (Fase c, sin transformar)
│   └── README.md
├── docs/
│   └── fase_a_definicion.md          # Fase a: definición del problema
├── src/
│   └── preprocessing.py              # Fase c: pipeline reutilizable (lo importa la Persona 3)
├── notebooks/
│   ├── 01_problema_y_eda.ipynb       # Fases a y b: notebook ejecutado (47 celdas)
│   └── 02_preprocesamiento.ipynb     # Fase c: limpieza, pipeline y verificaciones
└── results/
    ├── figures/                      # 7 figuras (Fase b) + 4 figuras 08–11 (Fase c)
    └── tables/                       # 11 tablas (Fase b) + 6 tablas p2_* (Fase c)
```

**Figuras**

| Archivo | Contenido |
|---|---|
| `01_target_distribucion.png` | Distribución de `Transported`. |
| `02_nulos_por_columna.png` | % de nulos por columna. |
| `03_nulos_categoricas_vs_target.png` | Nulos vs. categorías y tasa de `Transported` en las cuatro categóricas. |
| `04_numericas_distribuciones.png` | `Age` original y gastos tras `log1p`. |
| `05_tasa_target_categoricas.png` | Tasa de `Transported` por categoría (incluye `Deck` y `Side`). |
| `06_numericas_vs_target.png` | Tramos de edad y media de `log1p(gasto)` por categoría y clase. |
| `07_correlaciones_spearman.png` | Matriz de correlación de Spearman. |

**Tablas** (`results/tables/`): `resumen_columnas.csv`, `target_distribucion.csv`, `nulos_por_columna.csv`, `nulos_categoricas_vs_target.csv`, `numericas_resumen.csv`, `cardinalidad_variables.csv`, `tasa_target_categoricas.csv`, `numericas_por_target.csv`, `correlaciones_spearman_target.csv`, `pearson_vs_spearman_gastos.csv` y `handoff_fase_c.csv`.

## 4. Cómo reproducir

1. Instalar dependencias desde `Proyecto/`: `pip install -r requirements.txt` (pandas, numpy, matplotlib, scikit-learn, jupyterlab).
2. Abrir `notebooks/01_problema_y_eda.ipynb` y ejecutar todas las celdas, o desde `Proyecto/`:

   ```powershell
   jupyter nbconvert --to notebook --execute --inplace notebooks/01_problema_y_eda.ipynb
   ```

3. Para la Fase c, ejecutar también `notebooks/02_preprocesamiento.ipynb` (regenera `data/processed/`, tablas `p2_*` y figuras `08–11`; tarda ~10 s).
4. Los notebooks fijan `SEED = 42`, localiza `train.csv` en `data/raw/` dentro de `Proyecto/` (funciona ejecutando desde `Proyecto/` o desde `Proyecto/notebooks/`) y regenera figuras y tablas en `results/`.

## 5. Resultados clave del EDA

- **Calidad:** 0 duplicados exactos, 2.324 celdas nulas (1,91 %) en 12 columnas (~2,1–2,5 % cada una); el 24,0 % de las filas (2.087) tiene al menos un nulo, sin patrón conjunto (correlación máxima 0,025).
- **Variable más fuerte:** `CryoSleep` — 81,8 % de `Transported` si `True` (n = 3.037) frente a 32,9 % si `False` (n = 5.439).
- **Nulos categóricos:** los nulos no se alinean con ninguna categoría (tasas 48,8–51,2 %) → categoría `"Unknown"`.
- **Gastos:** 62,6–65,9 % ceros, mediana 0 y asimetría 6,3–12,6; **no se eliminan filas**; `log1p` reduce la asimetría a 1,09–1,20 y los outliers IQR de ~21 % a 0–0,33 %. Los cinco gastos tienen patrones distintos (`FoodCourt` va en sentido contrario a `RoomService`/`Spa`/`VRDeck`) y entran por separado.
- **Edad no lineal:** 70,0 % de transporte en niños de 0–12 años (n = 806) frente a ~47–49 % en adultos; correlación lineal −0,07.
- **Cabina:** `Deck` B 73,4 % y C 68,0 % frente a E 35,7 %; `Side` S 55,5 % vs P 45,1 %; `CabinNum` correlación −0,05.

## 6. Decisiones para la Fase c

Detalle en `docs/fase_a_definicion.md` y `results/tables/handoff_fase_c.csv`.

- **Solo `train.csv`** para EDA, entrenamiento y evaluación.
- **Nulos categóricos** (`HomePlanet`, `CryoSleep`, `Destination`, `VIP`): categoría `"Unknown"` + one-hot con `handle_unknown="ignore"`.
- **Nulos numéricos** (`Age` y los cinco gastos): mediana dentro del `Pipeline`.
- **Gastos:** no eliminar filas; `log1p` a los cinco gastos; no aplicar `log1p` a `Age`.
- **Cabina:** derivar `Deck`, `CabinNum` y `Side`; agrupar cubiertas raras; descartar la cadena cruda.
- **Anti-leakage:** imputación, codificación, `log1p` y escalado dentro de un `Pipeline`/`ColumnTransformer` ajustado solo con el pliegue de entrenamiento. Escalado solo para modelos que lo requieran (p. ej., `RobustScaler` tras `log1p`).
- **Mejora opcional:** explorar PCA/clustering sobre los gastos como extra no supervisado.
- **Categóricas:** one-hot porque son variables nominales de baja cardinalidad (2–8 valores); así cada categoría tiene su propio efecto sin inventar un orden ni distancias con IDs numéricos. `CabinNum` se trata como numérica y las categorías raras (`Deck = T`) pueden agruparse.

## 7. Fase c · Preprocesamiento (Persona 2)

**Código:** `src/preprocessing.py` · **Notebook:** `notebooks/02_preprocesamiento.ipynb`.

- **Limpieza:** 0 duplicados, sin valores imposibles; reglas de coherencia verificadas (ningún pasajero en criosueño ni menor de 13 años tiene gasto). No se elimina ninguna fila.
- **División:** 80/20 estratificada, `SEED = 42` → 6.954 filas de entrenamiento y 1.739 de validación (50,36 % / 50,37 % de `Transported`). Guardada **sin transformar** en `data/processed/`.
- **Pipeline** (`construir_preprocesador(escalar)`): `Cabin` → `Deck`/`CabinNum`/`Side` (`Deck = T` → `Otro`); categóricas con nulos a `Unknown` + *one-hot*; `Age` y `CabinNum` con mediana; gastos con mediana + `log1p` (asimetría ~6–8 → ~1,1–1,3); `RobustScaler` opcional. Salida: **33 columnas, 0 nulos**.
- **Anti-*leakage*:** todo dentro de un `Pipeline`; las medianas y categorías se aprenden solo con el conjunto de entrenamiento (verificado en el notebook).
- **Comprobación (CV estratificada de 5 *folds*, solo train):** Dummy 0,504 · regresión logística 0,777 ± 0,007 · *random forest* 0,799 ± 0,008 de *accuracy*. Son referencias para la Fase d, no resultados finales.
- **Traspaso a la Persona 3:** `results/tables/p2_handoff_fase_d.csv`.

```python
from src.preprocessing import cargar_y_dividir, construir_preprocesador
X_train, X_val, y_train, y_val = cargar_y_dividir()
pre = construir_preprocesador(escalar=True)   # True: lineales/SVM/KNN · False: árboles/boosting
```

## 8. Siguientes pasos

1. ~~**Persona 2:** pipeline de la Fase c~~ (completada).
2. **Persona 3:** comparar modelos lineales regularizados con árboles/boosting y ajustar hiperparámetros con CV estratificada.
3. **Persona 4:** evaluar con *accuracy* + matriz de confusión/F1/ROC-AUC y revisar los errores del modelo (niños, nulos imputados, etc.).
4. **Equipo:** continuar el trabajo dentro de esta carpeta `Proyecto/`, completar nombres y redactar el informe en PDF (8–12 páginas, sin código).

---

Datos de la competición [Spaceship Titanic](https://www.kaggle.com/competitions/spaceship-titanic) de Kaggle, usados con fines académicos.
