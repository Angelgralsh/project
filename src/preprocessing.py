"""Fase c - Preprocesamiento reproducible (Spaceship Titanic).

Uso desde un notebook o script:
    from src.preprocessing import cargar_y_dividir, construir_preprocesador
(las rutas son relativas a la raíz del proyecto, así que funciona desde
cualquier carpeta).
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, RobustScaler

RAIZ = Path(__file__).resolve().parents[1]  # carpeta raíz del proyecto
SEED = 42
GASTOS = ["RoomService", "FoodCourt", "ShoppingMall", "Spa", "VRDeck"]
CATEGORICAS = ["HomePlanet", "CryoSleep", "Destination", "VIP", "Deck", "Side"]
NUMERICAS = ["Age", "CabinNum"]


class IngenieriaVariables(BaseEstimator, TransformerMixin):
    """Deriva Deck/CabinNum/Side de Cabin, convierte booleanos a texto
    y elimina columnas que no se usan (PassengerId, Name, Cabin)."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        X = X.copy()
        cabina = X["Cabin"].str.split("/", expand=True).reindex(columns=range(3))
        X["Deck"] = cabina[0]
        X["CabinNum"] = pd.to_numeric(cabina[1], errors="coerce")
        X["Side"] = cabina[2]
        # Deck T solo tiene 5 filas: se agrupa en "Otro"
        X["Deck"] = X["Deck"].replace("T", "Otro")
        # CryoSleep y VIP mezclan True/False/NaN (tipo object): a texto
        for col in ["CryoSleep", "VIP"]:
            X[col] = X[col].map({True: "True", False: "False"})
        return X.drop(columns=["PassengerId", "Name", "Cabin"])


def cargar_y_dividir(ruta_csv=RAIZ / "data" / "raw" / "train.csv", test_size=0.2):
    """Lee train.csv y devuelve X_train, X_val, y_train, y_val (sin transformar)."""
    df = pd.read_csv(ruta_csv)
    y = df["Transported"].astype(int)
    X = df.drop(columns=["Transported"])
    return train_test_split(X, y, test_size=test_size, stratify=y, random_state=SEED)


def construir_preprocesador(escalar=False):
    """Pipeline completo: ingeniería de variables + imputación + codificación.

    escalar=True añade RobustScaler a las numéricas (para modelos lineales/SVM/KNN).
    """
    pasos_gastos = [
        ("imputar", SimpleImputer(strategy="median")),
        ("log1p", FunctionTransformer(np.log1p, feature_names_out="one-to-one")),
    ]
    pasos_num = [("imputar", SimpleImputer(strategy="median"))]
    if escalar:
        pasos_gastos.append(("escalar", RobustScaler()))
        pasos_num.append(("escalar", RobustScaler()))

    columnas = ColumnTransformer(
        [
            (
                "cat",
                Pipeline(
                    [
                        ("imputar", SimpleImputer(strategy="constant", fill_value="Unknown")),
                        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
                    ]
                ),
                CATEGORICAS,
            ),
            ("num", Pipeline(pasos_num), NUMERICAS),
            ("gasto", Pipeline(pasos_gastos), GASTOS),
        ]
    )
    columnas.set_output(transform="pandas")
    return Pipeline([("variables", IngenieriaVariables()), ("columnas", columnas)])


def guardar_division(X_train, X_val, y_train, y_val, carpeta=RAIZ / "data" / "processed"):
    """Guarda la división SIN transformar para que Persona 3 use el pipeline en CV."""
    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    X_train.assign(Transported=y_train).to_csv(carpeta / "train_split.csv", index=False)
    X_val.assign(Transported=y_val).to_csv(carpeta / "val_split.csv", index=False)
