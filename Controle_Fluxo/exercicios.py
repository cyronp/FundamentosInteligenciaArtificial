#Escreva um controle de fluxo condicional usando if, elif e else que indica se o seu Índice de Massa Corporal (IMC) 
# está dentro do padrão recomendado pela OMS. O condicional deve usar os itens na coluna Teste para as condições e os 
# itens na coluna Classificação em uma função print dentro da condicional:

peso = 50
altura = 1.75

IMC = peso / altura**2

if (IMC < 16):
    print("Magreza grave")

if (IMC > 16 < 17):
    print("Magreza moderada")

if (IMC > 17 < 18.5):
    print("Magreza leve")

if (IMC > 18.5 < 25):
    print("Saudável")

if (IMC > 25 < 30):
    print("Sobrepeso")

if (IMC > 30 < 35):
    print("Obesidade Grau I")

if (IMC > 35 < 40):
    print("Obesidade Grau II (severa)")

if (IMC > 40):
    print("Obesidade Grau III (mórbida)")