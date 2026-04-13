
print("\n")
print("Bem vindo a pesquisa de satisfação da TudoWeb!")
print("\n")
avaliacao_excelente = 0
avaliacao_ruim = 0

for numero_avaliacoes in range(50):
    input("Digite seu nome: ")
    input("Digite sua idade: ")
    avaliacao = int(input("""Digite um número correspondente a sua satisfação com o nosso atendimento: 
                          \n  1: EXCELENTE
                          \n  2: BOM 
                          \n  3: RUIM \n"""))
    if avaliacao == 1:
        avaliacao_excelente += 1
    elif avaliacao == 3:
        avaliacao_ruim += 1

print("Obrigado! A TudoWeb agradece pela sua participação.")
print(f"O resultado da pesquisa recebeu {avaliacao_excelente} avaliações EXCELENTE e { avaliacao_ruim} avaliações RUIM.\n")

