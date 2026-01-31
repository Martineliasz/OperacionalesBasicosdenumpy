import numpy as np

# Crear un array de 20 números enteros aleatorios entre 1 y 100
array = np.random.randint(1, 101, size=20)
print("Array:", array)

# Obtener estadísticas básicas
print("Suma:", np.sum(array))
print("Promedio:", np.mean(array))
print("Máximo:", np.max(array), "- Mínimo:", np.min(array))

# Ordenar de forma ascendente y descendente
print("Orden Ascendente:", np.sort(array))
print("Orden Descendente:", np.sort(array)[::-1])

# Filtrar valores pares y modificar impares
pares = array[array % 2 == 0]
array[array % 2 != 0] = -1
print("Valores Pares:", pares)
print("Array modificado:", array)

# Crear dos matrices aleatorias 4x4
matriz1 = np.random.randint(1, 51, size=(4, 4))
matriz2 = np.random.randint(1, 51, size=(4, 4))

print("Matriz 1:\n", matriz1)
print("Matriz 2:\n", matriz2)

# Operaciones básicas
print("Suma:\n", matriz1 + matriz2)
print("Resta:\n", matriz1 - matriz2)
print("Multiplicación Matricial:\n", np.dot(matriz1, matriz2))

# Transpuesta, determinante e inversa
print("Transpuesta de Matriz 1:\n", matriz1.T)
print("Determinante de Matriz 2:", np.linalg.det(matriz2))

# Verificar si la matriz 2 es invertible antes de calcular su inversa
if np.linalg.det(matriz2) != 0:
    print("Inversa de Matriz 2:\n", np.linalg.inv(matriz2))
else:
    print("Matriz 2 no es invertible.")

# Generar un array de 100 valores entre 0 y 10
datos = np.linspace(0, 10, 100)

# Aplicar funciones matemáticas
seno = np.sin(datos)
coseno = np.cos(datos)
exp = np.exp(datos)
raiz_cuadrada = np.sqrt(datos[datos > 5])

print("Seno de los valores:", seno)
print("Coseno de los valores:", coseno)
print("Exponencial de los valores:", exp)
print("Raiz cuadrada de valores mayores a 5:", raiz_cuadrada)