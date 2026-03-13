# Defina a variável x = 7:
# x * 2 é maior que 10?
# x / 3 é menor que 5?
# x ao quadrado é igual a 49?

x = 7
print(x * 2 > 10) # True

print(x / 3 < 5) # True

print(x**2 == 49) # True

# Defina a variável y = 3:
#y é menor que 10 e x é maior que 10?
#y é maior ou igual a 3 ou x é igual a 8?
#y não é igual a 4?

y = 3

print(y < 10, x > 10) # True, False
print(y >= 3, x == 8) # True, False
print(y != 4) # True

# Verifique se seu Índice de Massa Corporal (IMC) está dentro do padrão recomendado pela OMS:

peso = 50
altura = 1.75

IMC = peso / altura**2

print(IMC > 18.5 and IMC < 25) # False