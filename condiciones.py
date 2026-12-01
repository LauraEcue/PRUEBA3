""" #codigo malo

salarioBasico = float(input("Ingrese el salario mínimo: "))
sexo = input("Ingrese el sexo (M/F): ")
valorVentas = float(input("Ingrese el valor de las ventas: "))
SALARIOMINIMO = 1750905


if (salarioBasico < (SALARIOMINIMO * 2)) and (valorVentas >= 5000000) and (sexo == "F"):
    comision = valorVentas * 0.10
    salario = float(salarioBasico) + comision
    print("El salario de la persona es:", salario = salario)


if (salarioBasico < (SALARIOMINIMO * 2)) and (valorVentas >= 5000000) and (sexo == "M"):
    comision = valorVentas * 0.05
    salario = float(salarioBasico) + comision
    print("El salario de la persona es: ", salario)

print("=========================================================================================") """

#codigo limpio

""" "salarioBasico = float(input("Ingrese el salario mínimo: "))
sexo = input("Ingrese el sexo (M/F): ")
valorVentas = float(input("Ingrese el valor de las ventas: "))
SALARIOMINIMO = 1750905


if (salarioBasico < (SALARIOMINIMO * 2)) and (valorVentas >= 5000000):
    if sexo == "F":
        comision = valorVentas * 0.10
    else:
        comision = valorVentas * 0.05
    
    salario = float(salarioBasico) + comision
    print("El salario de la persona es:", salario) """

""" print ("==================================================================") """

""" edad = int(input("Ingrese su edad: "))
if edad <0 or edad > 100:
    print("Edad inválida. Por favor ingrese una edad entre 0 y 100.")
elif edad < 18:
    print("Eres menor de edad.")
else:
    print("Eres mayor de edad.")

if edad > 0 and edad < 100:
    if edad < 18:
        print("Eres menor de edad.")
    else:
        print("Eres mayor de edad.")
else:
    print("Edad inválida. Por favor ingrese una edad entre 0 y 100.") """

""" print ("========================================================================") """


""" 
numero = int(input("Ingrese un número entero positivo N: "))
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}") """


""" print("============================================================================") """


""" n = int(input("Ingresa un numero positivo: "))
suma = 0
for i in range(1, n + 1):
    suma += i
print(f"La suma de los primeros {n} numeros es: {suma}") """

""" print("============================================================================") """

numero = int(input("ingrese otro numero entero positivo N(o 0 para terminar): ")
             