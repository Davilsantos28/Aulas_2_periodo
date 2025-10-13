#Atividade 1:
print("Alo Mundo")

#Atividade 2:
numero = int(input("Qual o numero: "))
print(f"O seu numero foi {numero}")

#Atividade 3:
n1 = int(input("Qual o primeiro numero: "))
n2 = int(input("Qual o segundo numero: "))

soma = n1 + n2
print(f"O resultado é: {soma}")

#Atividade 4:
nt1 = float(input("Digite a nota 1: "))
nt2 = float(input("Digite a nota 2: "))
nt3 = float(input("Digite a nota 3: "))
nt4 = float(input("Digite a nota 4: "))

media = (nt1 + nt2 + nt3 + nt4) / 4
print(f"A media é: {media}")

#Atividade 5:
nome = input("Qual o seu nome: ")
senha = input("Qual a sua senha: ")

while nome == senha:
    print("A senha não pode ser a mesma do nome!!")
    senha = input("Qual sua senha:")

