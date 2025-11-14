numero_1 = input("Digite um numero: ")
numero_2 = input("Digite um outro numero: ")
int_numero1 = numero_1
int_numero2 = numero_2
if int_numero1 >= int_numero2:
    print(f"O {numero_1} é maior que o {numero_2} !")
elif int_numero1 <= int_numero2:
    print(f"O {numero_1} é menor que o {numero_2}!")
else:
    print("Digite algo valido!")