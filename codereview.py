def dividir(a, b):
    return a / b  # No valida división entre cero
def dividir(a: float, b: float) -> float:
    """Divide dos números, validando división entre cero."""
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b
