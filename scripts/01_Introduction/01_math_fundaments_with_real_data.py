import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# define SP500 ticker
sp500 = yf.Ticker("^GSPC")

# Download 10yo data
df_sp500 = sp500.history(period="10y", auto_adjust=True)

# Keep only the close column
df_sp500 = df_sp500[["Close"]].copy()

# Create the dialy return column
df_sp500["Return"] = df_sp500["Close"].pct_change()

# Delete the first nule value
df_sp500 = df_sp500.dropna()

# Show the first rows
print(df_sp500.head())

#---------------------------#

# Mean
mean_return = np.mean(df_sp500["Return"])

# Standard desviation
std_return = np.std(df_sp500["Return"])

print(f"Dialy average return: {mean_return:.5f}")
print(f"Dialy standard desviation: {std_return:.5f}")

#-----------------------------#
# Graph
plt.figure(figsize=(12, 5))
plt.plot(df_sp500["Close"])
plt.title("S&P 500 - Precio de cierre ajustado")
plt.xlabel("Fecha")
plt.ylabel("Precio (USD)")
plt.grid(True)
plt.show()

"""
NOTA: Precio vs. Retorno
- Precio (P_t): nivel absoluto en dinero/puntos (ej. USD). Es no estacionario (suele tener tendencia).
- Retorno simple (R_t): cambio relativo en porcentaje: R_t = (P_t - P_{t-1}) / P_{t-1}.
  Es adimensional (permite comparar activos distintos) y aproximadamente estacionario.
- En finanzas cuantitativas se trabaja con retornos para medir rendimiento y volatilidad (riesgo).
  Al calcular el retorno diario se pierde el primer dato (NaN), por eso se usa .dropna().
"""

#-----------------------------#
# Return graph

plt.figure(figsize=(12,4))
plt.plot(df_sp500["Return"])
plt.title("S&P 500 - Retornos diarios")
plt.xlabel("Fecha")
plt.ylabel("Retorno")
plt.grid(True)
plt.show()

#-----------------------------#
# Distribution graph

plt.figure(figsize=(10,4))
plt.hist(df_sp500["Return"], bins=50, density=True)
plt.title("Dialy S&P500 return histogram")
plt.xlabel("Retorno")
plt.ylabel("Frecuencia")
plt.show()

"""
Nota: Correlación con Dow Jones
- La correlación (rho / r) mide cómo se mueven dos activos entre sí (rango de -1 a 1):
  * Cercana a  1 -> movimientos alineados (suben y bajan juntos).
  * Cercana a  0 -> sin relación lineal (en la práctica, movimientos independientes).
  * Cercana a -1 -> movimientos opuestos (cuando uno sube, el otro tiende a bajar).
- Nota técnica: siempre se calcula sobre los RETORNOS, no sobre los precios,
  para evitar correlaciones falsas causadas por la tendencia alcista.
"""

#-----------------------------#

# Download Dow Jones price
djia_prices = yf.Ticker("^DJI").history(period="10y", auto_adjust=True)["Close"]

# Align both datasets
comparison_df = pd.DataFrame({
    'S&P 500': df_sp500['Close'],
    'Dow Jones': djia_prices
    }).dropna()

# Normalize
comparison_norm = (comparison_df / comparison_df.iloc[0])*100

# Graph
plt.figure(figsize=(12, 6))
plt.plot(comparison_norm['S&P 500'], label='S&P 500', alpha=0.8)
plt.plot(comparison_norm['Dow Jones'], label='Dow Jones', alpha=0.8)

plt.title("Comparative: S&P 500 vs Dow Jones (Normalized to 100)")
plt.xlabel("Date")
plt.ylabel("Relative Value")
plt.legend()
plt.grid(True)
plt.show()
