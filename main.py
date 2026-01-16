from database.db import criar_tabela_produtos
from services.produto_service import (
    cadastrar_produto,
    listar_produtos,
    buscar_produto_por_codigo_barras,
    buscar_produtos_por_descricao,
    atualizar_produto,
    excluir_produto_por_id
)

def menu():
    print("\n=== SISTEMA PERFUMATTA ===")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Editar produto")
    print("4 - Excluir produto")
    print("5 - Consultar produto")
    print("0 - Sair")

def cadastrar_produto_menu():
    print("\n--- Cadastro de Produto ---")

    codigo_barras = input("Código de barras: ")
    descricao = input("Descrição: ")
    categoria = input("Categoria: ")
    marca = input("Marca: ")

    try:
        preco_custo = float(input("Preço de custo: ").replace(",", "."))
        preco_venda = float(input("Preço de venda: ").replace(",", "."))
        quantidade = int(input("Quantidade em estoque: "))
    except ValueError:
        print("❌ Valores inválidos.")
        return

    sucesso = cadastrar_produto(
        codigo_barras,
        descricao,
        preco_custo,
        preco_venda,
        categoria,
        marca,
        quantidade
    )

    if sucesso:
        print("✅ Produto cadastrado com sucesso!")
    else:
        print("❌ Código de barras já cadastrado.")

def listar_produtos_menu():
    produtos = listar_produtos()

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    print("\n--- Produtos ---")
    for p in produtos:
        print(
            f"ID: {p[0]} | "
            f"Cód. Barras: {p[1]} | "
            f"Descrição: {p[2]} | "
            f"Venda: R$ {p[4]:.2f} | "
            f"Estoque: {p[7]}"
        )

def editar_produto_menu():
    print("\n=== EDITAR PRODUTO ===")
    print("1 - Buscar por código de barras")
    print("2 - Buscar por descrição")

    opcao = input("Escolha a forma de busca: ")

    produto = None

    if opcao == "1":
        codigo_barras = input("Informe o código de barras: ")
        produto = buscar_produto_por_codigo_barras(codigo_barras)

        if not produto:
            print("❌ Produto não encontrado.")
            return

    elif opcao == "2":
        descricao = input("Informe parte da descrição: ")
        produtos = buscar_produtos_por_descricao(descricao)

        if not produtos:
            print("❌ Nenhum produto encontrado.")
            return

        print("\nProdutos encontrados:")
        for i, p in enumerate(produtos, start=1):
            print(f"{i} - {p[2]} | Cód. Barras: {p[1]} | Qtde: {p[4]}")

        escolha = int(input("Escolha o produto: ")) - 1
        produto_id = produtos[escolha][0]

        produto = buscar_produto_por_codigo_barras(produtos[escolha][1])

    else:
        print("Opção inválida.")
        return

    print("\nProduto selecionado:")
    print(f"Descrição: {produto[2]}")
    print(f"Preço custo: R$ {produto[3]}")
    print(f"Preço venda: R$ {produto[4]}")
    print(f"Categoria: {produto[5]}")
    print(f"Marca: {produto[6]}")
    print(f"Quantidade: {produto[7]}")

    print("\nDigite ENTER para manter o valor atual")

    descricao = input("Nova descrição: ") or produto[2]
    preco_custo = input("Novo preço de custo: ") or produto[3]
    preco_venda = input("Novo preço de venda: ") or produto[4]
    categoria = input("Nova categoria: ") or produto[5]
    marca = input("Nova marca: ") or produto[6]
    quantidade = input("Nova quantidade: ") or produto[7]

    atualizar_produto(
        produto[0],
        descricao,
        float(preco_custo),
        float(preco_venda),
        categoria,
        marca,
        int(quantidade)
    )

    print("✅ Produto atualizado com sucesso.")

def excluir_produto_menu():
    print("\n=== EXCLUIR PRODUTO ===")
    codigo_barras = input("Informe o código de barras do produto: ")

    produto = buscar_produto_por_codigo_barras(codigo_barras)

    if not produto:
        print("❌ Produto não encontrado.")
        return

    print("\nProduto encontrado:")
    print(f"ID: {produto[0]}")
    print(f"Código de Barras: {produto[1]}")
    print(f"Descrição: {produto[2]}")
    print(f"Preço Venda: R$ {produto[3]:.2f}")
    print(f"Quantidade: {produto[4]}")

    confirmacao = input("\nDeseja realmente excluir este produto? (S/N): ").upper()

    if confirmacao == "S":
        excluir_produto_por_id(produto[0])
        print("✅ Produto excluído com sucesso.")
    else:
        print("❌ Exclusão cancelada.")

def consultar_produto_menu():
    print("\n=== CONSULTAR PRODUTO ===")
    print("1 - Buscar por código de barras")
    print("2 - Buscar por descrição")

    opcao = input("Escolha a forma de busca: ")

    if opcao == "1":
        codigo_barras = input("Informe o código de barras: ")
        produto = buscar_produto_por_codigo_barras(codigo_barras)

        if not produto:
            print("❌ Produto não encontrado.")
            return

        exibir_produto(produto)

    elif opcao == "2":
        descricao = input("Informe parte da descrição: ")
        produtos = buscar_produtos_por_descricao(descricao)

        if not produtos:
            print("❌ Nenhum produto encontrado.")
            return

        print("\nProdutos encontrados:")
        for i, p in enumerate(produtos, start=1):
            print(f"{i} - {p[2]} | Cód. Barras: {p[1]} | Qtde: {p[4]}")

        escolha = int(input("Escolha o produto: ")) - 1
        produto = produtos[escolha]

        produto_completo = buscar_produto_por_codigo_barras(produto[1])
        exibir_produto(produto_completo)

    else:
        print("Opção inválida.")

def exibir_produto(produto):
    print("\n=== DADOS DO PRODUTO ===")
    print(f"ID: {produto[0]}")
    print(f"Código de Barras: {produto[1]}")
    print(f"Descrição: {produto[2]}")
    print(f"Preço de Custo: R$ {produto[3]:.2f}")
    print(f"Preço de Venda: R$ {produto[4]:.2f}")
    print(f"Categoria: {produto[5]}")
    print(f"Marca: {produto[6]}")
    print(f"Quantidade em Estoque: {produto[7]}")

def main():
    criar_tabela_produtos()

    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_produto_menu()
        elif opcao == "2":
            listar_produtos_menu()
        elif opcao == "3":
            editar_produto_menu()
        elif opcao == "4":
            excluir_produto_menu()
        elif opcao == "5":
            consultar_produto_menu()
        elif opcao == "0":
            print("👋 Saindo...")
            break
        else:
            print("❌ Opção inválida.")

if __name__ == "__main__":
    main()
