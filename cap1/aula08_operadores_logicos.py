# OPERADORES LÓGICOS

# OPERADOR E (and)

# email     senha       LOGIN
# True      True        True
# True      False       False
# False     True        False
# False     False       False

email_correto = True
senha_correta = False

login = email_correto and senha_correta
# print(login)


# OPERADOR OU (or)

# sol       jogo_br     churras_dom
# True      True        True
# True      False       True
# False     True        True
# False     False       False

sol = False
jogo_br = False

churras_dom = sol or jogo_br
# print(churras_dom)


# OPERADOR DE NEGAÇÃO (not)

tem_cafe = False
print("Preciso comprar?", not tem_cafe)