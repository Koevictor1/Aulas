nome = input("Qual e seu nome? ")
sobrenome = input("E qual e seu sobrenome: ")
idade = int(input("Qual e a sua idadade? "))
ano_de_nascimento = 2025 - idade
maior_de_idade = idade >= 18
altura= float(input("Qual e a sua altura: "))
print(f"Seu nome é {nome} e seu sobrenome é {sobrenome}, sua idade {idade}, seu ano de nascimento é {ano_de_nascimento}, voce é maior de idade? {maior_de_idade} e para finalizar a sua altura é {altura}")