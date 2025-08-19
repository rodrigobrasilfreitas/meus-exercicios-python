# Planejador de custo de viagem
# Calcula o custo total de uma viagem com base na distância, consumo de veículo e preço de combustível.

# Entrada dos dados
distancia = float(input("Qual é a distância da viagem (Km): "))
consumo_do_veiculo = float(input("Qual é o consumo do veículo (Km/l): "))
preco_do_combustivel = float(input("Qual é o preço do combustível (R$): "))

# Cálculo do custo
litros_necessarios = distancia / consumo_do_veiculo
custo_total = litros_necessarios * preco_do_combustivel

# Exibição do resultado
print(f"Custo total da viagem: R${custo_total:.2f}")