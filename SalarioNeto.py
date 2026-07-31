# Programa 4: calculadora de salario neto
def calcular_salario_neto():
    print("--- Calculadora de Salario Neto ---")
    try:
        salario_bruto = float(input("Ingresa tu salario bruto (ej. 10000): "))
        porcentaje_impuestos = float(input("Ingresa el porcentaje de impuestos (ej. 16 para 16%): "))
        deducciones = float(input("Ingresa el total de otras deducciones en pesos: "))

        if salario_bruto < 0 or porcentaje_impuestos < 0 or deducciones < 0:
            print("Error: Los valores no pueden ser negativos.\n")
            return

        # Cálculo de los impuestos en dinero
        monto_impuestos = salario_bruto * (porcentaje_impuestos / 100)
        
        # El salario neto es el bruto menos impuestos y menos deducciones
        salario_neto = salario_bruto - monto_impuestos - deducciones

        print(f"\nResultados:")
        print(f"Salario Bruto: ${salario_bruto:.2f}")
        print(f"Menos Impuestos ({porcentaje_impuestos}%): ${monto_impuestos:.2f}")
        print(f"Menos Deducciones: ${deducciones:.2f}")
        print(f"Salario Neto Total: ${salario_neto:.2f}\n")

    except ValueError:
        print("Error: Entrada inválida. Ingresa solo números.\n")

if __name__ == "__main__":
    calcular_salario_neto()