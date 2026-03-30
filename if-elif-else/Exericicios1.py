#1
# qnt_macas = int(input("Digite a quantidade de maças vendidas: "))
# qnt_bananas = int(input("Digite a quantidade de bananas vendidas: "))
#
# if qnt_macas > qnt_bananas:
#     print("Você vendeu mais maças")
# elif qnt_macas < qnt_bananas:
#     print("Você vendeu mais bananas")
# else:
#     print("Você vendeu a mesma quantidade de maças e bananas")
#2
# atividadeA = int(input("Informe os dias para a atividade A: "))
# atividadeB = int(input("Informe os dias para a atividade B: "))
# atividadeC = int(input("Informe os dias para a atividade C: "))
#
# if atividadeA < 0  or atividadeB < 0 or atividadeC < 0:
#     print("Erro: Os dias nao podem ser negativos")
# else:
#     tempo_total = atividadeA + atividadeB + atividadeC
#     print(f"O tempo total das atividades foi de: {tempo_total} dias")
#3
# temp = int(input("Digite o temperatura atual em C: "))
# if temp > 25:
#     print("Alerta! Temperatura acima do limite permitido.")
# 4
# peso = int(input("Digite o seu peso em KG: "))
# altura = float(input("Digite o seu altura em metros: "))
# IMC = peso / (altura * altura)
# print(f"Seu IMC é {IMC:.2f}")
# if IMC < 18.5:
#     print("Abaixo do peso")
# elif IMC < 25:
#         print("Peso normal")
# else:
#     print("Sobrepeso")
#5 -
# despesas = float(input("Digite o total de despesas do mês: "))
# if despesas > 3000:
#     print("Atenção você ultrapassou o limite do orcamento")
# else:
#     print("Você esta dentro do orcamento")
#6
# horario_atual = int(input("Digite a hora atual (formato 24 horas): "))
# if horario_atual < 8 or horario_atual >= 18:
#     print("Acesso negado")
# else:
#     print("Acesso permitido")
#7
# notas = ["nota1", "nota2", "nota3"] #Lista não era necessaria só queria relembrar como calcular com base no tamanho dela
# nota1 = int(input("Digite a primeira nota: "))
# nota2 = int(input("Digite a segunda nota: "))
# nota3 = int(input("Digite a terceira nota: "))
# media = (nota1 + nota2 + nota3) / len(notas)
# print(f"Sua média é {media:.1f}")
# if media >= 7:
#     print("Aprovado")
# elif 5 <= media < 7:
#     print("Recuperação")
# else:
#     print("Reprovado")
#8
# distancia_percorrida = float(input("Digite a distância percorrida (em km): "))
# if distancia_percorrida <= 100:
#     print("Valor do pedágio: 10 reais")
# elif distancia_percorrida <= 200:
#     print("Valor do pedágio: 20 reais")
# else:
#     print("Valor do pedágio: 30 reais")
#9
# numero = int(input("Digite um numero inteiro: "))
# if numero % 2 == 0:
#     print("Par")
# else:
#     print("Impar")
#10
renda = float(input("Digite a renda mensal de Pedro: "))
parcela = float(input("Digite o valor da parcela desejada: "))

limite_parcela = renda * 0.30

if renda > 2000 and parcela <= limite_parcela:
    print("Empréstimo aprovado")
else:
    print("Empréstimo negado")
