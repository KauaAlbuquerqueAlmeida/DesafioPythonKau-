#Nomes: Kauã de Albuquerque Almeida, Matheus Villar e Miguel Borges
# Sistema de Controle de Estoque - Completo e Interativo

# ==========================
# ESTOQUE INICIAL
# ==========================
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

# ==========================
# MOVIMENTAÇÕES DO DIA
# ==========================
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
    ("grampeadores", "entrada", 15),
    ("cadernos", "saída", 50),
    ("marcadores", "saída", 90),
    ("apontadores", "entrada", 25),
    ("borrachas", "entrada", 10),
    ("papel A4", "saída", 30),
    ("clips", "entrada", 10),
]

# ==========================
# FUNÇÃO PARA EXIBIR ESTOQUE
# ==========================
def mostrar_estoque(estoque):
    print("=" * 50)
    print(f"{'Produto':<20} | {'Quantidade':<10}")
    print("-" * 50)
    for produto, quantidade in estoque.items():
        print(f"{produto.capitalize():<20} | {quantidade:<10}")
    print("=" * 50)

# ==========================
# ETAPA 1: RELATÓRIO INICIAL
# ==========================
print("=" * 50)
print(" RELATÓRIO INICIAL DO ESTOQUE ".center(50, "="))
mostrar_estoque(estoque_atual)

# ==========================
# ETAPA 2: MENU DE EDIÇÃO
# ==========================
while True:
    print("\nO que você deseja fazer?")
    print("1 - Adicionar novo produto")
    print("2 - Editar quantidade de produto existente")
    print("3 - Remover produto")
    print("4 - Continuar para processar movimentações")
    
    opcao = input("Escolha uma opção (1-4): ").strip()
    
    if opcao == "1":
        produto = input("Nome do novo produto: ").strip().lower()
        if produto in estoque_atual:
            print("⚠️ Produto já existe! Use a opção 2 para editar.")
        else:
            try:
                quantidade = int(input(f"Quantidade inicial para '{produto}': "))
                estoque_atual[produto] = quantidade
                print(f"✅ Produto '{produto}' adicionado com {quantidade} unidades.")
            except ValueError:
                print("❌ Quantidade inválida! Digite apenas números.")
    
    elif opcao == "2":
        produto = input("Nome do produto para editar: ").strip().lower()
        if produto not in estoque_atual:
            print("❌ Produto não encontrado no estoque.")
        else:
            try:
                quantidade = int(input(f"Nova quantidade para '{produto}': "))
                estoque_atual[produto] = quantidade
                print(f"✏️ Produto '{produto}' atualizado para {quantidade} unidades.")
            except ValueError:
                print("❌ Quantidade inválida! Digite apenas números.")
    
    elif opcao == "3":
        produto = input("Nome do produto para remover: ").strip().lower()
        if produto not in estoque_atual:
            print("❌ Produto não encontrado no estoque.")
        else:
            confirmar = input(f"Tem certeza que deseja remover '{produto}'? (s/n): ").strip().lower()
            if confirmar == "s":
                del estoque_atual[produto]
                print(f"🗑️ Produto '{produto}' removido do estoque.")
    
    elif opcao == "4":
        print("\n➡️ Prosseguindo para processar movimentações...\n")
        break
    else:
        print("❌ Opção inválida! Escolha de 1 a 4.")

# ==========================
# ETAPA 3: PROCESSAR MOVIMENTAÇÕES
# ==========================
for produto, tipo, quantidade in movimentacoes_dia:
    if produto not in estoque_atual:
        estoque_atual[produto] = 0

    if tipo == "entrada":
        estoque_atual[produto] += quantidade
    elif tipo == "saída":
        estoque_atual[produto] -= quantidade

# ==========================
# ETAPA 4: RELATÓRIO FINAL
# ==========================
reposicao = [produto for produto, qtd in estoque_atual.items() if qtd <= 50]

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