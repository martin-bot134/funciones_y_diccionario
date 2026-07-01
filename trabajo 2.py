def calcular_promedio(notas):
    suma = 0
    for elemento in notas:
        suma += elemento 
        promedio =suma /len(notas)
    return promedio



lista = []

cantidad = int(input("ingrese la cantidad de notas a agregar: "))
for i in range (cantidad):
    nota = float(input(f"ingrese su nota: "))
    lista.append(nota)

