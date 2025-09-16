# ESTRUTURAS CONDICIONAIS ENCADEADAS

'''

if condição1:
    bloco 1...
elif condição2:
    bloco 2...
else:
    bloco 3...

'''

nota = 2

# ENCADEANDO COM ELIF
if nota < 4:
    print("Reprovado")
elif nota < 6:
    print("Recuperação")
else:
    print("Aprovado")


# if nota < 4:
#     print("Reprovado")
# else:
#     if nota < 6:
#         print("Recuperação")
#     else:
#         print("Aprovado")


# IF EM 1 LINHA - VERIFICAÇÃO DE IDADE PARA DIRIGIR

idade = 10
print("Pode dirigir") if idade >= 18 else print("Muito novo para dirigir")