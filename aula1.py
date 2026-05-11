"""
O Cenário: Você recebeu uma lista com a idade de vários usuários do seu sistema. Você precisa separar apenas os usuários que são maiores de idade.
Os Dados: idades = [15, 22, 45, 12, 18, 30, 17, 60]
"""

lista_idade = [15, 22, 45, 12, 18, 30, 17, 60]
lista_maior = []

for idade in lista_idade:
    if idade >= 18:
        lista_maior.append(idade)


print(f"Maiores de idade: {lista_maior}")
