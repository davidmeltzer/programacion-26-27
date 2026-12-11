# Programación - Doble Grado en Ingeniería y Sistemas de Datos e Ingeniería Telemática
# Programación Multiparadigma para Sistemas de Datos – Grados en Ingeniería de Telecomunicación
# 2026/2027
# Archivo: T9_10_pandas/08-series-are-subscriptable-and-iterable.py


import pandas as pd


# From a list of floats
floats = [0.5, 2.0, 3.1415, -1.2]
index=["a", "b", "c", "d"]
s_floats = pd.Series(floats, index=index, name="floats")
print("Float Series with custom index:")
print(s_floats)
print(s_floats.index)
print()

# Series are subscriptable

# Iterate using integer positions
print("\nIterate using integer positions")
for i in range(len(s_floats)):
    print(i, s_floats.iloc[i])

# Series are iterable
print("\nIterate using the series iterable")
for value in s_floats:
    print(value)

# Indexes of series are iterable
print("\nIterate using the series index iterable")
for i in s_floats.index:
    print(i, s_floats[i])

# The items are iterable too
print("\nIterate using the series items iterable")
for index, value in s_floats.items():
    print(index, value)