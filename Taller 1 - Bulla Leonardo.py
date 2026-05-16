import time
arreglo = list(range(1_000_000))

numero = int(input("ingrese el numero que quiere buscar: "))

# Busqueda secuencial #
def busqueda_secuencial(arr,objetivo):
    for i in range(len(arr)):
        if arr[i] == objetivo:
            return i
    return -1

# Busqueda binaria #
def busqueda_binaria(arr,objetivo):
    izquierda = 0
    derecha = len(arr) -1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        if arr[medio] == objetivo:
            return medio
        elif arr[medio] < objetivo:
            izquierda = medio + 1
        else:
            derecha = medio - 1

    return -1

# Medicion de tiempo
# tiempo busqueda secuencial
inicio_secuencial = time.time()
resultado_secuencial = busqueda_secuencial(arreglo,numero)
fin_secuencual = time.time()

# tiempo busqueda binaria
inicio_binaria = time.time()
resultado_binaria = busqueda_binaria(arreglo,numero)
fin_binaria = time.time()

#resultado
print(" Resultados ")

#resultado busqueda secuencial
if resultado_secuencial != -1:
    print(f"Busqueda secuencial: numero encontrado en la posicion {resultado_secuencial}")
else:
    print("Busqueda sencuencial: numero no encontrado")

print(f"Tiempo de ejecucion: {fin_secuencual - inicio_secuencial:.6f} segundos")

#resultado busqueda binaria
if resultado_binaria != -1:
    print(f"Busqueda binaria: numero encontrado en la posicion {resultado_binaria}")
else:
    print("Busqueda binaria: numero no encontrado")

print(f"Tiempo de ejecucion: {fin_binaria - inicio_binaria:.6f} segundos")