def rotar_derecha(arr, m):
    n = len(arr)
    if n == 0:
        return arr
    m = m % n
    if m == 0:
        return arr
    
    for _ in range(m):
        arr.insert(0, arr.pop())
    return arr

arreglo = [1, 2, 3, 4]
m = 4

print(f"Arreglo original: {arreglo}")
print(f"Valor de m: {m}")

resultado = rotar_derecha(arreglo.copy(), m)
print(f"Resultado: {resultado}")
