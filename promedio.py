# Programa 2: promedio de tres numeros
def calcular_promedio():
    print("--- Cálculo del Promedio de Tres Números ---")
    try:
        # Solicitamos los tres números
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
        num3 = float(input("Ingresa el tercer número: "))

        # Calculamos el promedio
        promedio = (num1 + num2 + num3) / 3
        
        # Imprimimos los resultados formateando el decimal
        print(f"\nResultados:")
        print(f"Números ingresados: {num1}, {num2}, {num3}")
        print(f"El promedio exacto es: {promedio:.2f}\n")

    except ValueError:
        # Atrapamos el error si el usuario ingresa letras o símbolos
        print("Error: Entrada inválida. Por favor ingresa únicamente números.\n")

if __name__ == "__main__":
    calcular_promedio()