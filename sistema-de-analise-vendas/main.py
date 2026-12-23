import pandas as pd
from venda import Venda


url = 'sistema-de-analise-vendas/dados/vendas.csv'
dados = pd.read_csv(url)
dados.columns = dados.columns.str.strip()

lista_de_vendas = []

for i, linha in dados.iterrows():
    produto = linha['Produto']
    categoria = linha['Categoria']
    quantidade = linha['Quantidade']
    preco_unitario = linha['Preco_unitario']
    regiao = linha['Regiao']

    venda = Venda(produto, categoria, quantidade, preco_unitario, regiao)
    lista_de_vendas.append(venda)

lista_de_vendas[0].exibir_informacoes()
lista_de_vendas[1].aplicar_desconto(10)