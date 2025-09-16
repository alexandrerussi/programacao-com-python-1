nome = input("Digite seu nome: ")
print(nome)

idade = input("Digite sua idade")

# convertendo idade (str) para inteiro
idade = int(idade)

print(idade)
print(type(idade))

print("Seja bem-vindo, {}! Sua idade é {}".format(nome, idade))

print(nome.isnumeric())

endereco = input("Digite seu endereço: ").upper()
print(endereco)