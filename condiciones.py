salarioBasico = float(input("Ingrese el salario mínimo: "))
sexo = input("Ingrese el sexo (M/F): ")
valorVentas = float(input("Ingrese el valor de las ventas: "))
SALARIOMINIMO = 1750905


if (salarioBasico < (SALARIOMINIMO * 2)) and (valorVentas >= 5000000) and (sexo == "F"):
    comision = valorVentas * 0.10
    salario = float(salarioBasico) + comision
    print("El salario de la persona es:", salario)


if (salarioBasico < (SALARIOMINIMO * 2)) and (valorVentas >= 5000000) and (sexo == "M"):
    comision = valorVentas * 0.05
    salario = float(salarioBasico) + comision
    print("El salario de la persona es:", salario)

print("=========================================================================================")

salarioBasico = float(input("Ingrese el salario mínimo: "))
sexo = input("Ingrese el sexo (M/F): ")
valorVentas = float(input("Ingrese el valor de las ventas: "))
SALARIOMINIMO = 1750905


if (salarioBasico < (SALARIOMINIMO * 2)) and (valorVentas >= 5000000):
    if sexo == "F":
        comision = valorVentas * 0.10
    else:
        comision = valorVentas * 0.05
    
    salario = float(salarioBasico) + comision
    print("El salario de la persona es:", salario)
