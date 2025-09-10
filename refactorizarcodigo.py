def calcular_precio_total(productos):
    total = 0
    for producto in productos:
        if producto["categoria"] == "A":
            total += producto["precio"] * 1.15  # impuesto 15%
        elif producto["categoria"] == "B":
            total += producto["precio"] * 1.18  # impuesto 18%
    return total
#
IMPUESTOS = {"A": 0.15, "B": 0.18}

def calcular_precio_total(productos):
    total = 0
    for producto in productos:
        impuesto = IMPUESTOS.get(producto["categoria"], 0)
        total += producto["precio"] * (1 + impuesto)
    return total
