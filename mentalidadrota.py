try:
    precio = float("abc")  # Error
except:
    precio = 0  # “Parche” sin sentido
try:
    precio = float("abc")
except ValueError:
    print("Error: el valor no es numérico.")
    precio = 0
