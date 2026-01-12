"""
Calculadora de Índice de Masa Corporal (IMC)

Este programa calcula el IMC de una persona basándose en su peso y altura.
El IMC es una medida que relaciona el peso con la altura para determinar
si una persona se encuentra en un rango de peso saludable.

Fórmula: IMC = peso (kg) / (altura (m))^2

Autor: Domenica Alvarez
Fecha: Enero 2026
"""


def calcular_imc(peso_kg: float, altura_m: float) -> float:
    """
    Calcula el Índice de Masa Corporal.
    
    Args:
        peso_kg: Peso de la persona en kilogramos
        altura_m: Altura de la persona en metros
    
    Returns:
        float: El valor del IMC calculado
    """
    imc = peso_kg / (altura_m ** 2)
    return imc


def obtener_categoria_imc(imc: float) -> str:
    """
    Determina la categoría de salud según el valor del IMC.
    
    Args:
        imc: Valor del Índice de Masa Corporal
    
    Returns:
        str: Categoría de salud correspondiente al IMC
    """
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25.0:
        return "Peso normal"
    elif imc < 30.0:
        return "Sobrepeso"
    else:
        return "Obesidad"


def validar_numero_positivo(valor: float, nombre_campo: str) -> bool:
    """
    Valida que un número sea positivo y mayor que cero.
    
    Args:
        valor: Número a validar
        nombre_campo: Nombre del campo para mensajes de error
    
    Returns:
        bool: True si el valor es válido, False en caso contrario
    """
    if valor <= 0:
        print(f"Error: {nombre_campo} debe ser mayor que cero.")
        return False
    return True


def mostrar_resultado(peso_kg: float, altura_m: float, imc: float, categoria: str) -> None:
    """
    Muestra los resultados del cálculo del IMC de forma formateada.
    
    Args:
        peso_kg: Peso en kilogramos
        altura_m: Altura en metros
        imc: Valor del IMC calculado
        categoria: Categoría de salud
    """
    print("\n" + "=" * 50)
    print("RESULTADO DEL CÁLCULO DE IMC")
    print("=" * 50)
    print(f"Peso: {peso_kg:.2f} kg")
    print(f"Altura: {altura_m:.2f} m")
    print(f"IMC: {imc:.2f}")
    print(f"Categoría: {categoria}")
    print("=" * 50)
    print("\nReferencia de categorías:")
    print("  - Bajo peso: IMC < 18.5")
    print("  - Peso normal: 18.5 ≤ IMC < 25.0")
    print("  - Sobrepeso: 25.0 ≤ IMC < 30.0")
    print("  - Obesidad: IMC ≥ 30.0")
    print("=" * 50)


def ejecutar_calculadora() -> None:
    """
    Función principal que ejecuta la calculadora de IMC.
    Solicita datos al usuario, realiza cálculos y muestra resultados.
    """
    print("=" * 50)
    print("CALCULADORA DE ÍNDICE DE MASA CORPORAL (IMC)")
    print("=" * 50)
    print()
    
    # Variable de control para el flujo del programa
    calculo_exitoso: bool = False
    
    while not calculo_exitoso:
        try:
            # Solicitar peso al usuario
            peso_input: str = input("Ingrese su peso en kilogramos (kg): ")
            peso_kg: float = float(peso_input)
            
            # Validar que el peso sea positivo
            if not validar_numero_positivo(peso_kg, "El peso"):
                continue
            
            # Solicitar altura al usuario
            altura_input: str = input("Ingrese su altura en metros (m): ")
            altura_m: float = float(altura_input)
            
            # Validar que la altura sea positiva
            if not validar_numero_positivo(altura_m, "La altura"):
                continue
            
            # Validar rango razonable de altura (entre 0.5 y 3.0 metros)
            es_altura_valida: bool = 0.5 <= altura_m <= 3.0
            if not es_altura_valida:
                print("Error: La altura debe estar entre 0.5 y 3.0 metros.")
                continue
            
            # Calcular el IMC
            imc_calculado: float = calcular_imc(peso_kg, altura_m)
            
            # Obtener la categoría de salud
            categoria_salud: str = obtener_categoria_imc(imc_calculado)
            
            # Mostrar los resultados
            mostrar_resultado(peso_kg, altura_m, imc_calculado, categoria_salud)
            
            # Marcar el cálculo como exitoso
            calculo_exitoso = True
            
        except ValueError:
            # Manejo de error cuando el usuario ingresa un valor no numérico
            print("Error: Debe ingresar un número válido.")
            print("Por favor, intente nuevamente.\n")
        except ZeroDivisionError:
            # Manejo de error de división por cero (altura = 0)
            print("Error: La altura no puede ser cero.")
            print("Por favor, intente nuevamente.\n")
        except Exception as error:
            # Manejo de cualquier otro error inesperado
            print(f"Error inesperado: {error}")
            print("Por favor, intente nuevamente.\n")
    
    # Preguntar si desea realizar otro cálculo
    print()
    realizar_otro_calculo: str = input("¿Desea calcular otro IMC? (s/n): ")
    desea_continuar: bool = realizar_otro_calculo.lower() == 's'
    
    if desea_continuar:
        print("\n")
        ejecutar_calculadora()
    else:
        print("\n¡Gracias por usar la calculadora de IMC!")
        print("¡Cuide su salud!")


# Punto de entrada del programa
if __name__ == "__main__":
    ejecutar_calculadora()
