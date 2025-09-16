'''

Crie uma Calculadora de Elegibilidade para um benefício social, como o Auxílio Jovem Aprendiz.

O programa deve:

Coletar dados do usuário
Verificar os critérios exigidos
Informar se a pessoa pode ou não receber o benefício

------------------------------------------------------------

Seu programa deve pedir as seguintes informações ao usuário:

Nome
Idade
Cidade
Renda mensal
Status (estudante, trabalhador ou ambos)

------------------------------------------------------------


CRITÉRIOS
Ter entre 14 e 24 anos 
Morar em uma das cidades: São Paulo, Campinas, Salvador ou Recife
Ter renda mensal de até R$ 2000
Ser estudante ou ambos (estudante e trabalhador)

SAÍDA ESPERADA
João, você tem direito ao benefício!
Ana, infelizmente você não atende aos critérios.


'''

print("VERIFIQUE SE VOCÊ É ELEGÍVEL AO BENEFÍCIO DE JOVEM APRENDIZ")

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
cidade = input("Digite sua cidade: ")
renda_mensal = float(input("Digite sua renda mensal: "))
status = input("Digite seu status (estudante, trabalhador, ambos): ")


verifica_idade = idade >= 14 and idade <= 24
verifica_cidade = cidade == "sao paulo" or cidade == "campinas" or cidade == "salvador" or cidade == "recife" 
verifica_renda = renda_mensal <= 2000
verifica_status = status == "estudante" or status == "trabalhador" or status == "ambos"

verifica_elegibilidade = verifica_idade and verifica_cidade and verifica_renda and verifica_status

if verifica_elegibilidade:
    print(f"{nome}, você tem direito ao benefício!")
else:
    print(f"{nome}, infelizmente você não atende aos critérios.")