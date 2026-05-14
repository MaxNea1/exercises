#FizzBuzz order from 1-100

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print('FizzBuzz')
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

#Invertir una cadena (sin slicing)

def invertir_cadena(texto):
    invertida = ""
    for char in texto:
        invertida = char + invertida
    return invertida
print(invertir_cadena("Python"))

#Buscar duplicados en uns lista
def encontrar_duplicados(lista):
    vistos = set()
    duplicados = set()
    for x in lista:
        if x in vistos:
            duplicados.add(x)
        vistos.add(x)
    return list(duplicados)
print(encontrar_duplicados([1,2,3,2,4,5,1]))

#Secuencia de Fibonacci hasta N
def fibonacci(n):
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b

    return result

print(fibonacci(10))

#Contar Vocales

def contar_vocales(cadena):
    vocales = 'aeiouAEIOU'
    return sum(1 for char in cadena if char in vocales)
print(contar_vocales('Hola mundo'))

#numero primo

def es_primo(num):

    if num < 2: return False
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

#Bubble sort orderna la lista

def bubble_sort(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j] > lista[j +1]:
                lista[j], lista[j +1] = lista[j+ 1], lista[j]
        return lista
    

#Quick sort ordenamiento rapido

def quick_sort(lista):
    if len(lista) <=1:
        return lista
    
    pivote = lista[len(lista) // 2]
    izquierda = [x for x in lista if x < pivote]
    centro = [x for x  in lista if x == pivote]
    derecha = [x for x in lista if x > pivote]
    return quick_sort(izquierda) + centro + quick_sort(derecha)
    
