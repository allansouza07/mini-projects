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
