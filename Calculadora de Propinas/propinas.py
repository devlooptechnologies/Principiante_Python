# Calculadora de propinas

# Pedir datos al usuario
cuenta = float(input("¿Cuál es el total de la cuenta? "))
porcentaje = float(input("¿Qué porcentaje de propina quieres dar? (ej: 10, 15, 20): "))
personas = int(input("¿Entre cuántas personas se divide la cuenta? "))

# Calcular propina
propina = cuenta * (porcentaje / 100)

# Total a pagar
total = cuenta + propina

# Dividir entre personas
por_persona = total / personas

# Mostrar resultado
print("\n--- RESULTADO ---")
print(f"Total con propina: {total}")
print(f"Cada persona debe pagar: {por_persona}")