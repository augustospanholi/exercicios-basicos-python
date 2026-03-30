#1
# clientes = ["João", "Maria", "Carlos", "Ana", "Beatriz"]
#
# for cliente in clientes:
#     print(cliente)
#2
# contador = 0
#
# while contador < 10:
#     print("Processando dados...")
#     contador += 1
#3
contador = 0

# while contador < 5:
#     print("Bem-vindo ao Buscante!")
#     contador += 1
#ou
# for i in range(5):
#     print("Bem-vindo ao Buscante!")
#4
# valores = [10, 20, 30, 40, 50]
# soma = 0
# for valor in valores:
#     soma += valor
# print(soma)
#5
# projetos = ["website", "jogo", "análise de dados", None, "aplicativo móvel"]
#
# for projeto in projetos:
#     if projeto is None:
#         print("Projeto ausente")
#         continue
#     print(projeto)
#6
# livros = ["1984", "Dom Casmurro", "O Pequeno Príncipe", "O Hobbit", "Orgulho e Preconceito"]
#
# for livro in livros:
#     if livro == "O Hobbit":
#         print(f"Livro encontrado: {livro}")
#         break
#7
# estoque = 5
#
# while estoque > 0:
#     estoque -= 1
#     print(f"Venda realizada! Estoque restante: {estoque}")
#
# print("Estoque esgotado")
#8
# for i in range(10, 0, -1):
#     if i % 2 == 0:
#         print(f"Faltam apenas {i} segundos - Não perca essa oportunidade!")
#     else:
#         print(f"A contagem continua: {i} segundos restantes.")
# print("Aproveite a promoção agora!")
#9
# livros = [
#     {"nome": "1984", "estoque": 5},
#     {"nome": "Dom Casmurro", "estoque": 0},
#     {"nome": "O Pequeno Príncipe", "estoque": 3},
#     {"nome": "O Hobbit", "estoque": 0},
#     {"nome": "Orgulho e Preconceito", "estoque": 2}
# ]
#
# for livro in livros:
#     if livro["estoque"] > 0:
#         print(livro["nome"])