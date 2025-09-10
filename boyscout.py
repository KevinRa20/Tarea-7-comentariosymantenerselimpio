def getdata(d):
    return d["x"] if "x" in d else None

def obtener_valor(diccionario: dict, clave: str):
    """Obtiene el valor de un diccionario de forma segura."""
    return diccionario.get(clave)

