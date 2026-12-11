# Programación - Doble Grado en Ingeniería y Sistemas de Datos e Ingeniería Telemática
# Programación Multiparadigma para Sistemas de Datos – Grados en Ingeniería de Telecomunicación
# 2026/2027
# Archivo: T9_10_ejemplo_26_27/obtener_datos.py

import requests
import pandas as pd

def obtener_texto_de_url(url: str, **kwargs) -> tuple[int, str]:
    """Obtiene el texto de una URL mediante una petición HTTP GET.

    Si se proporciona el diccionario ``cabeceras`` en ``kwargs``,
    se envían como cabeceras de la petición.

    Args:
        url: Dirección a la que se realiza la petición.
        **kwargs: Opciones adicionales; se utiliza ``cabeceras`` para
            especificar las cabeceras HTTP.

    Returns:
        Una tupla con el código de estado HTTP y el texto de la respuesta.
    """
    pass

def obtener_estaciones() -> pd.DataFrame:
    """Obtiene el inventario de estaciones meteorológicas de AEMET.

    Consulta la API de AEMET y convierte los datos recibidos en un
    ``DataFrame``.

    Returns:
        Un ``DataFrame`` con los datos de las estaciones si las consultas
        tienen éxito; en caso contrario, devuelve ``None``.
    """
    pass

def obtener_observaciones() -> pd.DataFrame:
    """Obtiene las observaciones meteorológicas de AEMET.

    Consulta la API de observaciones de AEMET y convierte los datos
    recibidos en un ``DataFrame``.

    Returns:
        Un ``DataFrame`` con las observaciones si las consultas tienen
        éxito; en caso contrario, devuelve ``None``.
    """
    pass
        
def main():

    tabla_estaciones: pd.DataFrame = obtener_estaciones()
    # Guardar la tabla de estaciones en el fichero "estaciones.csv"

    tabla_observaciones: pd.DataFrame = obtener_observaciones()
    # Guardar la tabla de observaciones en el fichero "observaciones.csv"

if __name__ == "__main__":
    main()