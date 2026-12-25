import numpy as np

"""
MÓDULO: Álgebra Lineal para Finanzas
- Escalar: un solo valor (ej. precio o retorno de un activo).
- Vector de pesos (w): proporción del capital en cada activo; regla de oro: sum(w) == 1 (100%).
- Producto punto (w @ r): retorno esperado del portafolio = sum(w_i * r_i).
- Matriz de covarianza (Sigma): en la diagonal va la varianza (riesgo propio) de cada activo;
  fuera de la diagonal va la covarianza entre pares (clave para diversificación).
- Transpuesta (w.T): cambia filas por columnas para alinear dimensiones al multiplicar matrices.
"""

# ---- 1. Vector definition ---- 
# Let be a wallet with 3 actives: Amazon, Google and Apple
actives = ["Google", "Apple", "Amazon"]
weights = np.array([0.4,0.35,0.25])
expected_returns = np.array([0.12, 0.15, 0.09])

print(f"weight sum: {np.sum(weights)}")

# ---- 2. Calc of the portfolio return ----
# np.dot it's the dot product
portfolio_return = np.dot(weights,expected_returns)
print(f"The wallet expected return is: {portfolio_return:.2%}")
# : format rules, .2 it's 2 decimals, % multiplies by 100

# ---- 3. Matrix, risc and co movement ----
# Let be a fake 3x3 matrix, the numbers in the principal diagonal are the variance
cov_matrix = np.array([
    [0.04, 0.01, 0.02], #Google
    [0.01, 0.09, 0.03], #Apple
    [0.02, 0.03, 0.05], #Amazon
])

# Total portfolio risk
# Transposed weight * cov_matrix
portfolio_variance = np.dot(weights.T, np.dot(cov_matrix, weights))
portfolio_volatility = np.sqrt(portfolio_variance)

print(f"Wallet volatility (risk): {portfolio_volatility:.2%}")
