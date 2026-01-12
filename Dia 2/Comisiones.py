nombre=input("Por favor, ingrese su nombre: ")
ventas = int(input("Por favor, ingrese su ventas: "))
comision=round(ventas*13/100,2)
print(f"Hola {nombre}, tu comisión es: {comision}")