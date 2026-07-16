celsius = float(input("Ingrese la temperatura en Celsius: "))
opcion = input("Convertir a Fahrenheit (F) o Kelvin (K): ").upper()
match opcion:
    case "F":
        resultado = celsius * 9/5 + 32
        print("La temperatura en Fahrenheit es:", resultado)
    case "K":
        resultado = celsius + 273.15
        print("La temperatura en Kelvin es:", resultado)
    case _:
        print("Opción no válida")