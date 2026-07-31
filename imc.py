# Programa 3: calculadora de IMC
def calcular_imc():
    print("--- Calculadora de Índice de Masa Corporal (IMC) ---")
    try:
        peso = float(input("Ingresa tu peso en kilogramos (ej. 75.5): "))
        altura = float(input("Ingresa tu altura en metros (ej. 1.78): "))

        if peso <= 0 or altura <= 0:
            print("Error: El peso y la altura deben ser mayores a cero.\n")
            return

        # La fórmula del IMC es peso / (altura al cuadrado)
        imc = peso / (altura ** 2)

        print(f"\nResultados:")
        print(f"Tu IMC es: {imc:.2f}\n")

    except ValueError:
        print("Error: Entrada inválida. Usa únicamente números (y punto para decimales).\n")

if __name__ == "__main__":
    calcular_imc()