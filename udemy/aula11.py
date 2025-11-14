"""
Faça um programa que peça ao usuário para digitar um número inteiro,
informe se este número é par ou ímpar. Caso o usuário não digite um número
inteiro, informe que não é um número inteiro.
"""
numero = input("Digite um número inteiro: ")

try: 
    conversao_inteiro = int(numero)
except: 
    print("Isso não é um número inteiro")

if conversao_inteiro % 2 == 0:
    print("O número é Par")

elif conversao_inteiro % 2 != 0:
    print("O número é ímpar")

print(f"O {numero} final é")


