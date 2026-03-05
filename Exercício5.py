import math

# Declaração de variáveis
a = int
b = int
c = int
delta = int
raiz1 = int
raiz2 = int

# Início
a = int(input("Digite o valor de a: "))
b = int(input("Digite o valor de b: "))
c = int(input("Digite o valor de c: "))
delta = (b ** 2) - 4 * a * c
raiz1 = (-b + (math.sqrt(delta))) / (2 * a)
raiz2 = (-b - (math.sqrt(delta))) / (2 * a)
print ("Valor da raiz1: ", raiz1)
print ("Valor da raiz2: ", raiz2)

#Fim