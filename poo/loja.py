from abc import ABC, abstractmethod

class Produto(ABC):
    """Classe abstrata base para todos os produtos"""
    
    def __init__(self, nome, preco_base):
        self.nome = nome
        self.preco_base = preco_base
    
    @abstractmethod
    def calcular_preco_final(self):
        """Método abstrato que deve ser implementado pelas subclasses"""
        pass
    
    def __str__(self):
        return f"{self.nome} (R$ {self.preco_base:.2f})"

class ProdutoFisico(Produto):
    """Classe para produtos físicos que incluem custo de frete"""
    
    def __init__(self, nome, preco_base, custo_frete):
        super().__init__(nome, preco_base)
        self.custo_frete = custo_frete
    
    def calcular_preco_final(self):
        """Calcula preço final incluindo custo do frete"""
        return self.preco_base + self.custo_frete
    
    def __str__(self):
        return f"{super().__str__()} + frete R$ {self.custo_frete:.2f}"

class ProdutoDigital(Produto):
    """Classe para produtos digitais que incluem taxa de serviço"""
    
    def __init__(self, nome, preco_base, taxa_servico):
        super().__init__(nome, preco_base)
        self.taxa_servico = taxa_servico
    
    def calcular_preco_final(self):
        """Calcula preço final incluindo taxa de serviço"""
        return self.preco_base + self.taxa_servico
    
    def __str__(self):
        return f"{super().__str__()} + taxa R$ {self.taxa_servico:.2f}"

def main():
    """Função principal que simula o carrinho de compras"""
    
    # Criando produtos para o carrinho
    carrinho = [
        ProdutoFisico("Livro: Python para Iniciantes", 50.00, 15.00),
        ProdutoFisico("Caneca Personalizada", 25.00, 8.50),
        ProdutoDigital("E-book: Aprendendo Django", 35.00, 2.50),
        ProdutoDigital("Curso Online: Web Development", 200.00, 10.00),
        ProdutoFisico("Livro: Algoritmos e Estruturas de Dados", 80.00, 12.00),
        ProdutoDigital("E-book: Data Science na Prática", 45.00, 3.00)
    ]
    
    print("=" * 50)
    print("CARRINHO DE COMPRAS - LOJA VIRTUAL")
    print("=" * 50)
    
    total_compra = 0.0
    
    # Usando polimorfismo para calcular preços finais
    for i, produto in enumerate(carrinho, 1):
        preco_final = produto.calcular_preco_final()
        total_compra += preco_final
        
        print(f"\n{i}. {produto}")
        print(f"   Preço final: R$ {preco_final:.2f}")
    
    print("\n" + "=" * 50)
    print(f"TOTAL DA COMPRA: R$ {total_compra:.2f}")
    print("=" * 50)

if __name__ == "__main__":
    main()
