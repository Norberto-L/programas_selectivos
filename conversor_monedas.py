pesos = float(input("Ingrese la cantidad en pesos mexicanos: "))
moneda = input("Ingrese la moneda destino (USD, EUR, THB, JPY, KRW, AUD, PEN, CAD, VES, ARS): ").upper()
match moneda:
    case "USD":
        resultado = pesos * 0.058
    case "EUR":
        resultado = pesos * 0.053
    case "THB":
        resultado = pesos * 2.05
    case "JPY":
        resultado = pesos * 8.85
    case "KRW":
        resultado = pesos * 79.50
    case "AUD":
        resultado = pesos * 0.088
    case "PEN":
        resultado = pesos * 0.22
    case "CAD":
        resultado = pesos * 0.080
    case "VES":
        resultado = pesos * 2.15
    case "ARS":
        resultado = pesos * 58.30
    case _:
        resultado = None
if resultado is not None:
    print("El equivalente es:", resultado, moneda)
else:
    print("Moneda no válida")