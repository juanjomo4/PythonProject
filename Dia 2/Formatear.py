# Formatear cadenas
edad = input("Dime tu edad: ")
print("Tu edad: " + edad)
edad = int(edad)
nueva_edad = 1 + edad
x=4
y=12
print("Mis números son {} y {}".format(x, y))
print("La suma de mi edad({}) mas la edad del año({}) que viene es: {}".format(edad,nueva_edad,edad+nueva_edad))
marca="BMW"
modelo="Serie 5"
color="Azul"
print(f"El auto es: {marca} - {modelo} de color: {color}")
puntos_anteriores = 875
puntos_nuevos = 350
puntos_totales=puntos_anteriores+puntos_nuevos
print(f"Has ganado {puntos_nuevos} puntos! En total, acumulas {puntos_totales} puntos")