# ===========================
# DESAFIO FINAL - MINI SISTEMA ESCOLAR
# Regras:
# - 3 notas (0 a 10) -> média
# - Média < 4         => Reprovado por nota
# - 4 <= média < 6    => Recuperação
# - Média >= 6        => Aprovado
# - Faltas > 25% do total de aulas => Reprovado por falta (sobrepõe a nota)
# Opções:
# [1] Avaliar aluno (único)
# [2] Avaliar vários alunos (até digitar FIM)
# [0] Sair
# ===========================

op = -1
while op != 0:
    print("\n=== MINI SISTEMA ESCOLAR ===")
    print("[1] Avaliar aluno")
    print("[2] Avaliar vários alunos (FIM para encerrar)")
    print("[0] Sair")
    op = int(input("Opção: "))

    # ---------------------------
    # OPÇÃO 1: AVALIAR UM ALUNO
    # ---------------------------
    if op == 1:
        # Ler 3 notas com validação de faixa (0..10)
        soma = 0.0
        i = 1
        while i <= 3:
            nota = float(input(f"Nota {i} (0 a 10): "))
            while nota < 0 or nota > 10:
                print("Nota inválida! Digite um valor entre 0 e 10.")
                nota = float(input(f"Nota {i} (0 a 10): "))
            soma += nota
            i += 1

        media = soma / 3
        print(f"Média: {media:.2f}")

        # Ler dados de frequência
        total_aulas = int(input("Total de aulas: "))
        while total_aulas <= 0:
            print("Total de aulas deve ser maior que 0.")
            total_aulas = int(input("Total de aulas: "))

        faltas = int(input("Número de faltas: "))
        while faltas < 0 or faltas > total_aulas:
            print("Faltas inválidas! Digite entre 0 e o total de aulas.")
            faltas = int(input("Número de faltas: "))

        # Decisão final (faltas sobrepõem a nota)
        limite = 0.25 * total_aulas
        if faltas > limite:
            situacao = "Reprovado por falta"
        elif media < 4:
            situacao = "Reprovado por nota"
        elif media < 6:
            situacao = "Recuperação"
        else:
            situacao = "Aprovado"

        print("Situação final:", situacao)

    # ----------------------------------------------
    # OPÇÃO 2: AVALIAR VÁRIOS ALUNOS (SENTINELA FIM)
    # ----------------------------------------------
    elif op == 2:
        # desafio extra
        print("avaliar varios alunos - desafio extra")

    # -----------
    # SAIR
    # -----------
    elif op == 0:
        print("Encerrando...")

    # -----------
    # INVÁLIDA
    # -----------
    else:
        print("Opção inválida.")
