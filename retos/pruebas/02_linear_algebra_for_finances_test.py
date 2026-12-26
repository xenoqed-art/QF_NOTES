import contextlib
import io
import os
import runpy
import numpy as np

practica = os.environ["PRACTICA_PATH"]

buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    ns = runpy.run_path(practica)
salida = buffer.getvalue()

# 1. Validacion de activos y vectores
assert "actives" in ns, "Falta definir la lista 'actives'."
assert len(ns["actives"]) == 3, "'actives' debe contener exactamente 3 activos."

assert "weights" in ns, "Falta definir el vector 'weights'."
weights = ns["weights"]
assert isinstance(weights, np.ndarray), "'weights' debe ser un arreglo de numpy (np.ndarray)."
assert weights.shape == (3,), (
    f"'weights' debe tener forma (3,), pero tiene {weights.shape}. Revisa comas y puntos decimales."
)
assert np.isclose(np.sum(weights), 1.0, atol=1e-6), (
    f"Los pesos deben sumar 1.0 (100%), pero suman {np.sum(weights):.4f}."
)

assert "expected_returns" in ns, "Falta definir el vector 'expected_returns'."
expected_returns = ns["expected_returns"]
assert isinstance(expected_returns, np.ndarray), "'expected_returns' debe ser un np.ndarray."
assert expected_returns.shape == (3,), (
    f"'expected_returns' debe tener forma (3,), pero tiene {expected_returns.shape}."
)

# 2. Validacion del retorno esperado del portafolio
assert "portfolio_return" in ns, "Falta definir 'portfolio_return'."
ret_esperado = float(np.dot(weights, expected_returns))
assert np.isclose(ns["portfolio_return"], ret_esperado, rtol=1e-6), (
    "'portfolio_return' no coincide con el producto punto entre 'weights' y 'expected_returns'."
)

# 3. Validacion de la matriz de covarianza
assert "cov_matrix" in ns, "Falta definir 'cov_matrix'."
cov_matrix = ns["cov_matrix"]
assert isinstance(cov_matrix, np.ndarray), "'cov_matrix' debe ser un np.ndarray."
assert cov_matrix.shape == (3, 3), (
    f"'cov_matrix' debe ser una matriz 3x3, pero tiene forma {cov_matrix.shape}."
)
assert np.allclose(cov_matrix, cov_matrix.T, atol=1e-8), (
    "'cov_matrix' debe ser simetrica (cov(i, j) == cov(j, i))."
)
assert np.all(np.diag(cov_matrix) > 0), (
    "Las varianzas en la diagonal principal de 'cov_matrix' deben ser positivas."
)

# 4. Validacion de varianza y volatilidad
assert "portfolio_variance" in ns, "Falta definir 'portfolio_variance'."
var_esperada = float(weights.T @ cov_matrix @ weights)
assert np.isclose(ns["portfolio_variance"], var_esperada, rtol=1e-6), (
    "'portfolio_variance' no coincide con la forma cuadratica w^T * cov_matrix * w."
)

assert "portfolio_volatility" in ns, "Falta definir 'portfolio_volatility'."
vol_esperada = float(np.sqrt(var_esperada))
assert np.isclose(ns["portfolio_volatility"], vol_esperada, rtol=1e-6), (
    "'portfolio_volatility' no coincide con la raiz cuadrada de 'portfolio_variance'."
)

# 5. Validacion del formato de salida (:.2%)
fmt_ret = f"{ret_esperado:.2%}"
fmt_vol = f"{vol_esperada:.2%}"
assert fmt_ret in salida, (
    f"Falta imprimir el retorno del portafolio formateado a 2 decimales porcentuales (se esperaba '{fmt_ret}')."
)
assert fmt_vol in salida, (
    f"Falta imprimir la volatilidad del portafolio formateada a 2 decimales porcentuales (se esperaba '{fmt_vol}')."
)

print("Todas las pruebas de algebra lineal pasaron correctamente.")
