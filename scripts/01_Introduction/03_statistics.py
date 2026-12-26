import numpy as np
import matplotlib.pyplot as plt

# 1. Simulation of the actives during a year (252 days)
np.random.seed(42) # it spawn the same numbers
a_returns = np.random.normal(0.001, 0.002, 252) # a active (stable)
b_returns = np.random.normal(0.002, 0.05, 252) # b active (volatil)

# 2. Statistic calculus
a_average = np.mean(a_returns)
a_volatility = np.std(a_returns)

b_average = np.mean(b_returns)
b_volatility = np.std(b_returns)

# 3. Correlation calculus
correlation = np.corrcoef(a_returns,b_returns)[0,1]

# ---- results ----
print(f"A active - mid return: {a_average:.4%}, risk (vol): {a_volatility:.2%}")
print(f"B active - mid return: {b_average:.4%}, risk (vol): {b_volatility:.2%}")
print(f"correlation between A and B: {correlation:.2f}")

# 4. Visualisation (scatter plot)
plt.figure(figsize=(8,6))
plt.scatter(a_returns, b_returns, alpha=0.5, color='purple')
plt.title(f"Relationship between Asset A and Asset B (Corr: {correlation:.2f})")
plt.xlabel("Asset A Returns")
plt.ylabel("Asset B Returns")
plt.axhline(0, color='black', lw=1)
plt.axvline(0, color='black', lw=1)
plt.grid(True, alpha=0.3)
plt.show()
