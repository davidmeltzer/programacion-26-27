# Programación - Doble Grado en Ingeniería y Sistemas de Datos e Ingeniería Telemática
# Programación Multiparadigma para Sistemas de Datos – Grados en Ingeniería de Telecomunicación
# 2026/2027
# Archivo: T9_10_ejemplo_26_27/procesar_datos.py



import pandas as pd

def obtener_tabla_de_fichero(nombre_fichero: str) -> pd.DataFrame:
    """Lee las estaciones de un fichero CSV y devuelve sus datos en
     un dataframe de pandas.

    Args:
        nombre_fichero: Ruta del fichero CSV que contiene las estaciones.

    Returns:
        Un DataFrame con los datos de las estaciones.
    """
    ...

def procesar_datos_de_estaciones(tabla_estaciones: pd.DataFrame):
    """Procesa información concreta de las estaciones.

    Visualiza la información que se pide y obtiene otras tablas
    según se requiere a partir de la tabla inicial.

    Args:
        tabla_estaciones: DataFrame con los datos de las estaciones.

    Returns:
        None. El resultado del procesamiento se muestra o se genera
        a partir de la tabla proporcionada.
    """

    # Escribir en la salida estándar el número de filas de la tabla.
    # Un DataFrame es Sizeable.
    ...

    # Escribir en la salida estándar los nombres de las columnas de la tabla.
    # Aprovechar que el atributo columnas es iterable:
    # https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.columns.html
    ...

    # Obtener un nuevo DataFrame, a partir de tabla_estaciones, que contenga
    # sólo las filas con las estaciones de la comunidad de Madrid. Usar una
    # serie booleana para seleccionar las filas que cumplen la condición.
    ...
   
    # Escribir en la salida estándar los nombres de las estaciones de la
    # Comunidad de Madrid.
    # Aprovechar que una serie Series es iterable:
    ...

    # Obtener un nuevo DataFrame, a partir de tabla_estaciones, que contenga
    # sólo las filas de las estaciones que se encuentran a una altitud de más de
    # 1000 metros sobre el nivel del mar. Usar una serie booleana para
    # seleccionar las filas que cumplen la condición.
    ...
    
    # Escribir en la salida estándar los nombres de las provincias donde hay
    # estaciones que se encuentran a más de 1000 metros sobre el nivel del mar.
    # 1. Consultar el uso del método Series.unique():
    # https://pandas.pydata.org/docs/reference/api/pandas.Series.unique.html
    2. # Sabiendo que una serie Series es iterable, ¿es posible usar set() para
    # obtener valores sin repetición?
    ...

    # Escribir en la salida estándar la altitud media en metros de todas las
    # estaciones.
    # Consultar el uso del método Series.mean():
    # https://pandas.pydata.org/docs/reference/api/pandas.Series.mean.html
    ...

    # Escribir en la salida estándar el nombre de las estaciones que
    # se encuentran a una altitud por debajo de la altitud media.
    # Verificar que son 499 estaciones.
    ...

    # Escribir en la salida estándar la altitud máxima a la que hay una o más
    # estaciones.
    # Consultar el uso del método Series.max():
    # https://pandas.pydata.org/docs/reference/api/pandas.Series.max.html
    ...

    # Escribir en la salida estándar el nombre de la estación (o estaciones) que
    # se encuentra a la máxima altitud.
    ...


def main():

    tabla_estaciones = obtener_tabla_de_fichero('estaciones.csv')
    procesar_datos_de_estaciones(tabla_estaciones)


if __name__ == "__main__":
    main()