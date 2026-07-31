# Programa 1:area del rectangulo
def calcular_area():
    print("--- Cálculo del Área de un Rectángulo ---")
    try:
        base = float(input("Ingresa la base del rectángulo: "))
        altura = float(input("Ingresa la altura del rectángulo: "))

        if base <= 0 or altura <= 0:
            print("Error: Las medidas deben ser mayores a cero.\n")
            return

        area = base * altura
        
        print(f"\nResultados:")
        print(f"Base: {base} | Altura: {altura}")
        print(f"El área del rectángulo es: {area}\n")

    except ValueError:
        print("Error: Entrada inválida. Por favor ingresa únicamente números.\n")

if __name__ == "__main__":
    calcular_area()