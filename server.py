import math
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request


BASE_DIR = Path(__file__).resolve().parent

app = Flask(__name__)
modelos = {
    "fahrenheit": (joblib.load(BASE_DIR / "modelo_fahrenheit.pkl"), "°F"),
    "kelvin": (joblib.load(BASE_DIR / "modelo_kelvin.pkl"), "K"),
}


@app.get("/")
def inicio():
    return render_template("index.html")


@app.post("/convertir")
def convertir():
    datos = request.get_json(silent=True)
    if not isinstance(datos, dict) or "celsius" not in datos or "conversion" not in datos:
        return jsonify({"error": "Envía un objeto JSON con 'celsius' y 'conversion'."}), 400

    conversion = datos["conversion"]
    if not isinstance(conversion, str) or conversion not in modelos:
        return jsonify({"error": "La conversión debe ser 'fahrenheit' o 'kelvin'."}), 400

    valor = datos["celsius"]
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        return jsonify({"error": "El valor de Celsius debe ser un número."}), 400

    celsius = float(valor)
    if not math.isfinite(celsius):
        return jsonify({"error": "El valor de Celsius debe ser un número finito."}), 400

    modelo, unidad = modelos[conversion]
    resultado = round(float(modelo.predict(pd.DataFrame({"Celsius": [celsius]}))[0][0]), 10)
    return jsonify({"resultado": resultado, "unidad": unidad})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
