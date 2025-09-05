#projeto feito por Paulo Henrique Nunes Pereira
for i in range(3):
    print(f"\nProduto {i + 1}")
    nome = input("Digite o nome do produto: ")
    preco_anterior = float(input("Digite o preço do mês anterior (R$): "))
    preco_atual = float(input("Digite o preço do mês atual (R$): "))
    variacao = ((preco_atual - preco_anterior) / preco_anterior) * 100
    if variacao > 0:
        if variacao > 10:
            print(f"{nome}: aumento de {variacao:.2f}% - AUMENTO ABUSIVO")
        else:
            print(f"{nome}: aumento de {variacao:.2f}%")
    elif variacao < 0:
        print(f"{nome}: queda de {variacao:.2f}%")
    else:
        print(f"{nome}: preço estável ({variacao:.2f}%)")
