class Venda():
    def __init__(self, produto, categoria, quantidade, preco_unitario, regiao):
        self.produto = produto 
        self.categoria = categoria 
        self.quantidade = quantidade 
        self._preco_unitario = preco_unitario 
        self.regiao = regiao 
        self.valor_total = self._preco_unitario * self.quantidade

    def valor_total_venda(self):
        print(f"Valor total da venda {self.produto}: R$", self.valor_total)

    def exibir_informacoes(self):
        print(f'Produto: {self.produto}\nCategoria: {self.categoria}\nQuantidade: {self.quantidade}\nPreço unitário: {self._preco_unitario}\nValor total: {self.valor_total}\nRegião: {self.regiao}')
    
    def aplicar_desconto(self, desconto):
        self.valor_total = self.valor_total * (1.00 - (desconto/100))
        print(f"Desconto aplicado!\nNovo valor: {self.valor_total}")

    @property
    def preco_unitario(self):
        return self._preco_unitario
    
    @preco_unitario.setter
    def preco_unitario(self, valor):
        self._preco_unitario = valor
        self.valor_total = self.preco_unitario * self.quantidade

venda1 = Venda('Nike Air Max','Vestuário',2, 700,'Norte')
venda2 = Venda('Garrafa Adidas','Item Pessoal',4, 40,'Santo André')
venda3 = Venda('Camisa polo Lacoste','Vestuário',1, 400,'Leste')
venda4 = Venda('Bola de Vôlei Mikaza','Item Esportivo',1, 100,'Osasco')
venda5 = Venda('Camiseta Corinthians','Vestuário',3, 450,'Norte')
venda6 = Venda('Chuteira Umbro','Vestuário',1, 200,'Sul')
venda7 = Venda('Mochila Nike','Item Pessoal',6, 340,'Centro')
venda8 = Venda('Camiseta Santos','Vestuário',4, 450,'Guarulhos')
venda9 = Venda('Garrafa Flamengo','Item Pessoal',5, 190,'Oeste')
venda10 = Venda('Adidas Samba','Vestuário',1, 700,'Guarulhos')

venda1.valor_total_venda()
venda10.exibir_informacoes()
venda10.aplicar_desconto(50)