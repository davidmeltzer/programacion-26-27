# Programación - Doble Grado en Ingeniería y Sistemas de Datos e Ingeniería Telemática
# Programación Multiparadigma para Sistemas de Datos – Grados en Ingeniería de Telecomunicación
# 2026/2027
# Archivo: T9_10_pandas/04-indexes-ambiguity.py


import pandas as pd


s = pd.Series(['a', 'b', 'c'], index=[10, 20, 30])
print(s)
print()

print( f"s[20]: {s.loc[20]}" ) # Indexación por etiqueta numérica. Ambiguedad: ¿hay 20 elementos antes?
print( f"s[1]: {s.iloc[1]}" )  # Indexación por posición. Eliminación de ambiguedad.
