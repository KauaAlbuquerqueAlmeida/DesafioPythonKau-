#Nomes: Kauã de Albuquerque Almeida, Matheus Villar e Miguel Borges
# Sistema de Controle de Estoque - Relatório Bonito

# Estoque inicial com pelo menos 8 itens
estoque_atual = {
    "canetas": 150,
    "cadernos": 95,
    "borrachas": 60,
    "lápis": 200,
    "marcadores": 80,
    "papel A4": 500,
    "clips": 300,
    "post-its": 70,
}

# Lista de movimentações com pelo menos 15 operações
movimentacoes_dia = [
    ("canetas", "saída", 25),
    ("cadernos", "entrada", 10),
    ("borrachas", "saída", 50),
    ("lápis", "saída", 180),
    ("marcadores", "entrada", 30),
    ("papel A4", "saída", 480),
    ("clips", "saída", 270),
    ("post-its", "entrada", 20),
    ("canetas", "entrada", 40),
    ("grampeadores", "entrada", 15),  # Produto novo
    ("cadernos", "saída", 50),
    ("marcadores", "saída", 90),
    ("apontadores", "entrada", 25),  # Produto novo
    ("borrachas", "entrada", 10),
    ("papel A4", "saída", 30),
    ("clips", "entrada", 10),
]

# Processamento das movimentações
for produto, tipo, quantidade in movimentacoes_dia:
    # Adiciona produto novo ao estoque, se não existir
    if produto not in estoque_atual:
        estoque_atual[produto] = 0

    if tipo == "entrada":
        estoque_atual[produto] += quantidade
    elif tipo == "saída":
        estoque_atual[produto] -= quantidade

# Identificar produtos em nível baixo (<= 50 unidades)
reposicao = [produto for produto, qtd in estoque_atual.items() if qtd <= 50]

# Exibir relatório final bonito
print("=" * 50)
print(" RELATÓRIO FINAL DO ESTOQUE ".center(50, "="))
print("=" * 50)
print(f"{'Produto':<20} | {'Quantidade':<10} | {'Status'}")
print("-" * 50)

for produto, quantidade in estoque_atual.items():
    status = "✅ OK"
    if produto in reposicao:
        status = "⚠️ Reposição!"
    print(f"{produto.capitalize():<20} | {quantidade:<10} | {status}")

print("=" * 50)
print("\n📢 Produtos que precisam de reposição:")
if reposicao:
    for produto in reposicao:
        print(f"- {produto.capitalize()} (Estoque: {estoque_atual[produto]})")
else:
    print("Nenhum produto precisa de reposição! ✅")