import random

def generar_palabra():
    """Genera una palabra aleatoria de 4 letras minúsculas."""
    return ''.join(chr(random.randint(97, 122)) for _ in range(4))

def generar_matriz(n):
    """Genera una matriz cuadrada de tamaño n x n con palabras aleatorias."""
    return [[generar_palabra() for _ in range(n)] for _ in range(n)]

def tiene_vocal(palabra):
    """Verifica si una palabra contiene al menos una vocal."""
    return any(v in palabra for v in 'aeiou')

def contar_vocales_divide_venceras(matriz):
    """Cuenta cuántas palabras tienen vocal usando divide y vencerás."""
    n = len(matriz)

    # Caso base: matriz de 1x1
    if n == 1:
        return 1 if tiene_vocal(matriz[0][0]) else 0

    # Si n > 1, dividimos en 4 submatrices
    mitad = n // 2

    # Submatrices
    m1 = [fila[:mitad] for fila in matriz[:mitad]]  # superior izquierda
    m2 = [fila[mitad:] for fila in matriz[:mitad]]  # superior derecha
    m3 = [fila[:mitad] for fila in matriz[mitad:]]  # inferior izquierda
    m4 = [fila[mitad:] for fila in matriz[mitad:]]  # inferior derecha

    # Divide y vencerás
    return (contar_vocales_divide_venceras(m1) +
            contar_vocales_divide_venceras(m2) +
            contar_vocales_divide_venceras(m3) +
            contar_vocales_divide_venceras(m4))

def mostrar_matriz(matriz):
    """Imprime la matriz en forma de cuadrado."""
    for fila in matriz:
        print(' '.join(fila))

def main():
    n = int(input("Ingrese el tamaño de la matriz (por ejemplo 8): "))
    if n <= 0 or (n & (n - 1)) != 0:
        print("El tamaño debe ser una potencia de 2 (por ejemplo 2, 4, 8, 16...) para dividir correctamente.")
        return

    matriz = generar_matriz(n)
    print("\nMatriz generada:\n")
    mostrar_matriz(matriz)

    resultado = contar_vocales_divide_venceras(matriz)
    print(f"\nCantidad de palabras con al menos una vocal: {resultado}")

if __name__ == "__main__":
    main()