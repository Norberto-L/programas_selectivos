parcial = float(input("Ingrese calificación de parciales: "))
proyecto = float(input("Ingrese calificación del proyecto: "))
examen = float(input("Ingrese calificación del examen: "))
final = parcial * 0.4 + proyecto * 0.3 + examen * 0.3
print("La calificación final es:", final)