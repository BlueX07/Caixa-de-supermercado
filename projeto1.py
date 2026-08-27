total = 0
quantidade = 0

preco = float(input("Digite o preço do produto (0 para finalizar): "))

while preco != 0:
    total += preco
    quantidade += 1

    preco = float(input("Digite o preço do produto (0 para finalizar): "))
    
    if quantidade > 0:
        media = total / quantidade
    else:
        media = 0

print("Quantidade de produtos: ", quantidade)
print("Valor total da compra: R$", total)
print("Valor médio dos produtos: R$", media)