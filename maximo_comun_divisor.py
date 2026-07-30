#Programa maximo comun divisor
import math

def mcd(a, b):
    a = abs(a)
    b = abs(b)

    if a == 0 and b == 0:
        return 0
    while b != 0:
        a,b = b, a % b
    return a

numero1 = int(input("Ingresar un numero"))
numero2 = int(input("Ingresar un numero"))

resultado = mcd(numero1, numero2)
resultado_math = math.gcd(numero1, numero2)

print(f"MCD calculado: {resultado}")
print(f"MCD calculado con math: {resultado_math}")

print("Los resultados sí coinciden" if resultado == resultado_math else "Los resultados no coinciden")

if numero1 == 0 and numero2 == 0:
    print("Caso especial: ambos numeros son cer")
else:
    print("Programa terminado")