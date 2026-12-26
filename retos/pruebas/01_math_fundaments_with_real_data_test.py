import os
import runpy
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

practica = os.environ["PRACTICA_PATH"]

conteo = {"figuras": 0, "histogramas": 0}
_orig_figure = plt.figure
_orig_hist = plt.hist


def _track_figure(*args, **kwargs):
    conteo["figuras"] += 1
    return _orig_figure(*args, **kwargs)


def _track_hist(*args, **kwargs):
    conteo["histogramas"] += 1
    return _orig_hist(*args, **kwargs)


plt.figure = _track_figure
plt.hist = _track_hist

try:
    ns = runpy.run_path(practica)
finally:
    plt.figure = _orig_figure
    plt.hist = _orig_hist

# 1. Validacion de df_sp500
assert "df_sp500" in ns, "Falta definir 'df_sp500'."
df_sp500 = ns["df_sp500"]
assert isinstance(df_sp500, pd.DataFrame), "'df_sp500' debe ser un DataFrame de pandas."
assert {"Close", "Return"}.issubset(df_sp500.columns), (
    "'df_sp500' debe contener las columnas 'Close' y 'Return'."
)
assert len(df_sp500) > 2000, (
    f"'df_sp500' tiene muy pocas filas ({len(df_sp500)}); verifica que descargaste 10 anos ('10y')."
)
assert df_sp500[["Close", "Return"]].isna().sum().sum() == 0, (
    "'df_sp500' aun contiene valores nulos; falta limpiar con dropna()."
)

retornos_esperados = df_sp500["Close"].pct_change().iloc[1:]
assert np.allclose(df_sp500["Return"].iloc[1:], retornos_esperados, rtol=1e-5, atol=1e-8), (
    "La columna 'Return' no coincide con el cambio porcentual diario de 'Close'."
)

# 2. Validacion de estadisticos
assert "mean_return" in ns, "Falta definir 'mean_return'."
assert "std_return" in ns, "Falta definir 'std_return'."
assert np.isclose(ns["mean_return"], np.mean(df_sp500["Return"]), rtol=1e-5), (
    "'mean_return' no coincide con el promedio de df_sp500['Return']."
)
assert np.isclose(ns["std_return"], np.std(df_sp500["Return"]), rtol=1e-3), (
    "'std_return' no coincide con la desviacion estandar de df_sp500['Return']."
)

# 3. Validacion de comparativa y normalizacion base 100
assert "djia_prices" in ns, "Falta definir 'djia_prices' con los cierres del Dow Jones."
assert "comparison_df" in ns, "Falta definir 'comparison_df'."
comparison_df = ns["comparison_df"]
assert isinstance(comparison_df, pd.DataFrame), "'comparison_df' debe ser un DataFrame."
assert {"S&P 500", "Dow Jones"}.issubset(comparison_df.columns), (
    "'comparison_df' debe tener las columnas 'S&P 500' y 'Dow Jones'."
)
assert comparison_df.isna().sum().sum() == 0, (
    "'comparison_df' contiene nulos; falta alinear eliminando filas incompletas."
)
assert len(comparison_df) > 2000, "'comparison_df' tiene muy pocas filas alineadas."

assert "comparison_norm" in ns, "Falta definir 'comparison_norm'."
comparison_norm = ns["comparison_norm"]
assert np.allclose(comparison_norm.iloc[0][["S&P 500", "Dow Jones"]], [100.0, 100.0], atol=1e-6), (
    "La primera fila de 'comparison_norm' debe empezar exactamente en 100 para ambos indices."
)
norm_esperada = (comparison_df / comparison_df.iloc[0]) * 100
assert np.allclose(comparison_norm[["S&P 500", "Dow Jones"]], norm_esperada[["S&P 500", "Dow Jones"]], rtol=1e-5), (
    "'comparison_norm' no coincide con la normalizacion base 100 respecto al primer valor."
)

# 4. Validacion de graficas
assert conteo["figuras"] >= 4, (
    f"Se esperaban 4 graficas distintas (precio, retornos, histograma y comparativa), se crearon {conteo['figuras']}."
)
assert conteo["histogramas"] >= 1, "Falta generar el histograma de distribucion de retornos."

print("Todas las pruebas pasaron correctamente.")
