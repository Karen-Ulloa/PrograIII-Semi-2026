from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "datos_temperaturas.csv"
MODEL_PATHS = {
    "Fahrenheit": BASE_DIR / "modelo_fahrenheit.pkl",
    "Kelvin": BASE_DIR / "modelo_kelvin.pkl",
}


def main() -> None:
    temperaturas = pd.read_csv(CSV_PATH)
    entradas = temperaturas[["Celsius"]]

    for unidad, ruta_modelo in MODEL_PATHS.items():
        salidas = temperaturas[[unidad]]
        modelo = LinearRegression()
        modelo.fit(entradas, salidas)
        predicciones = modelo.predict(entradas)

        print(f"{unidad} - Error cuadrático medio (MSE): {mean_squared_error(salidas, predicciones):.12f}")
        print(f"{unidad} - Coeficiente de determinación (R²): {r2_score(salidas, predicciones):.12f}")

        joblib.dump(modelo, ruta_modelo)
        print(f"Modelo guardado en: {ruta_modelo}")


if __name__ == "__main__":
    main()
