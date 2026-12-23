import pandas as pd
from main import lista_de_vendas

dados = pd.read_csv('sistema-de-analise-vendas/dados/vendas.csv')
dados.columns = dados.columns.str.strip()

print()
print("FATURAMENTO".center(50))
acumulador = 0 
parametro = 0
maior_valor = None


for linha in lista_de_vendas:
    acumulador += linha.valor_total

for linha in lista_de_vendas: 
    if linha.valor_total > parametro:
        parametro = linha.valor_total
        maior_valor = linha
    
print(f'Faturamento total: R${acumulador}\nProduto com maior faturamento: {maior_valor.produto} com R${maior_valor.valor_total}')

print()
print("VENDAS".center(50))
acumulador_vendas = 0 
parametro = 0
maior_valor = None


for linha in lista_de_vendas:
    acumulador_vendas += linha.quantidade

for linha in lista_de_vendas: 
    if linha.quantidade > parametro:
        parametro = linha.quantidade
        maior_valor = linha
    
print(f'Total de vendas: {acumulador_vendas}\nProduto com mais vendas: {maior_valor.produto}, {maior_valor.quantidade} unidades')

print()
print("TICKET MÉDIO".center(50))
media = round((acumulador / acumulador_vendas),2)
print(f'Ticket Médio da empresa: R${media}')

print()
print("REGIÕES COM MAIS VENDAS".center(50))
agrupamento_regiao = dados.groupby('Regiao')['Quantidade'].sum().sort_values(ascending = False)
print(agrupamento_regiao)

print()
print("MAIORES VENDAS".center(20))
dados['Faturamento'] = dados['Preco_unitario'] * dados['Quantidade']
maiores_vendas = dados.sort_values(by='Faturamento',ascending = False)
limitador = 0

print(maiores_vendas[['Produto','Regiao','Faturamento']].head(5))
