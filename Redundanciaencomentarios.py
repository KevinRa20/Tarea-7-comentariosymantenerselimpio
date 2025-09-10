def calcular_area_cuadrado(lado):
    # Esta función calcula el área de un cuadrado
    # Multiplica el lado por el mismo lado
    area = lado * lado
    return area
#
def calcular_area_cuadrado(lado: float) -> float:
    """Calcula el área de un cuadrado a partir de su lado."""
    return lado * lado
