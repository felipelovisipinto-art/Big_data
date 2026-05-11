"""
Exercício 2: Métricas de Vendas (Agregação)
O Cenário: Você tem os valores (em Reais) das vendas dos últimos 7 dias de uma loja. Seu objetivo é calcular o faturamento total e a média diária.
vendas = [150.50, 320.00, 105.20, 450.80, 200.00, 95.00, 310.50]
"""

vendas = [150.50, 320.00, 105.20, 450.80, 200.00, 95.00, 310.50]
total_vendas = 0
maior_venda = 0

for valor in vendas:
    total_vendas += valor

media = total_vendas / len(vendas)

for maior_valor in vendas:
    if maior_valor > maior_venda:
        maior_venda = maior_valor


print(
    f"A media dos valores foi:{media:.2f}\nO valor total foi: {total_vendas:.2f}\nO maior valor foi: {maior_venda}"
)
