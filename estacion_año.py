mes = input("Ingrese el mes: ").lower()
match mes:
    case "diciembre" | "enero" | "febrero":
        estacion = "Invierno"
    case "marzo" | "abril" | "mayo":
        estacion = "Primavera"
    case "junio" | "julio" | "agosto":
        estacion = "Verano"
    case "septiembre" | "octubre" | "noviembre":
        estacion = "Otoño"
    case _:
        estacion = "Mes no válido"
print("La estación del año es:", estacion)