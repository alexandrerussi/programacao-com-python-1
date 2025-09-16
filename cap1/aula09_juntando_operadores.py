# CENÁRIO

# a partir do ano nascimento de um usuário, verifique se o voto dele é opcional

# recebendo o ano de nascimento
ano_nascimento = int(input("Digite seu ano de nascimento: "))
print(ano_nascimento)

ano_atual = 2025

# convertendo ano de nascimento para idade
idade = ano_atual - ano_nascimento

print(f"Idade: {idade}")

# verifica voto opcional para menores de idade
verifica_menor_idade = idade >= 16 and idade < 18
print("Verificação de idade de voto menor idade: ", verifica_menor_idade)


# verifica voto opcional para maiores de idade (idosos)
verifica_maior_idade = idade > 70
print("Verificação de idade de voto maior idade: ", verifica_maior_idade)

verifica_voto_opcional = verifica_menor_idade or verifica_maior_idade

print("Voto é opcional? ", verifica_voto_opcional)