# Reto 01: Fundamentos matematicos con datos reales (S&P 500 vs Dow Jones)
# Escribe tu codigo debajo de cada paso sin mirar el script maestro.

# 1. Importa las cuatro librerias necesarias (yfinance, numpy, matplotlib.pyplot y pandas).


# 2. Crea el objeto ticker del S&P 500 (variable 'sp500') y descarga 10 anos de historial con precios ajustados (variable 'df_sp500').


# 3. Conserva unicamente la columna 'Close' en 'df_sp500' como una copia independiente.


# 4. Crea la columna 'Return' con el retorno simple diario a partir de 'Close' y elimina las filas con valores nulos.


# 5. Imprime las primeras filas de 'df_sp500'.


# 6. Calcula el promedio diario ('mean_return') y la desviacion estandar diaria ('std_return') de 'Return', e imprimelos con 5 decimales.


# 7. Grafica la serie historica del precio de cierre ajustado de 'df_sp500' con titulo, etiquetas de ejes y cuadricula.


# 8. Grafica la serie de retornos diarios de 'df_sp500' con titulo, etiquetas de ejes y cuadricula.


# 9. Grafica el histograma de densidad de los retornos diarios con 50 intervalos (bins), titulo y etiquetas.


# 10. Descarga 10 anos de precios de cierre ajustados del Dow Jones (variable 'djia_prices').


# 11. Une ambos cierres en un DataFrame alineado sin nulos (variable 'comparison_df' con columnas 'S&P 500' y 'Dow Jones').


# 12. Normaliza 'comparison_df' para que ambas series inicien en base 100 (variable 'comparison_norm').


# 13. Grafica ambas series normalizadas en la misma figura con etiquetas, leyenda, titulo y cuadricula.
