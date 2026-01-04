import json
import os

# Nome do arquivo onde os dados serão salvos
ARQUIVO_ESTOQUE = "estoque.json"

def carregar_dados():
    """Carrega os dados do arquivo JSON se ele existir."""
    if os.path.exists(ARQUIVO_ESTOQUE):
        with open(ARQUIVO_ESTOQUE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def salvar_dados(estoque):
    """Salva o dicionário atual no arquivo JSON."""
    with open(ARQUIVO_ESTOQUE, 'w', encoding='utf-8') as f:
        json.dump(estoque, f, indent=4, ensure_ascii=False)

def adicionar_produto(estoque):
    print("\n--- Adicionar Novo Produto ---")
    nome = input("Nome do produto: ").strip()
    if nome in estoque:
        print("Erro: Este produto já existe no estoque.")
        return
    
    try:
        preco = float(input("Preço: "))
        qtd = int(input("Quantidade inicial: "))
        estoque[nome] = {"preco": preco, "quantidade": qtd}
        salvar_dados(estoque)
        print(f"Produto '{nome}' cadastrado com sucesso!")
    except ValueError:
        print("Erro: Use apenas números para preço e quantidade.")

def atualizar_produto(estoque):
    print("\n--- Atualizar Informações ---")
    nome = input("Nome do produto que deseja alterar: ").strip()
    if nome in estoque:
        try:
            estoque[nome]["preco"] = float(input("Novo preço: "))
            estoque[nome]["quantidade"] = int(input("Nova quantidade: "))
            salvar_dados(estoque)
            print("Dados atualizados com sucesso!")
        except ValueError:
            print("Erro nas informações fornecidas.")
    else:
        print("Produto não encontrado.")

def registrar_venda(estoque):
    """Nova funcionalidade: Diminui a quantidade baseada em uma venda."""
    print("\n--- Registrar Venda ---")
    nome = input("Nome do produto vendido: ").strip()
    if nome in estoque:
        try:
            qtd_venda = int(input(f"Quantidade vendida (Disponível: {estoque[nome]['quantidade']}): "))
            if qtd_venda <= estoque[nome]["quantidade"]:
                estoque[nome]["quantidade"] -= qtd_venda
                salvar_dados(estoque)
                total = qtd_venda * estoque[nome]["preco"]
                print(f"Venda registrada! Total: R${total:.2f}")
            else:
                print("Erro: Estoque insuficiente.")
        except ValueError:
            print("Quantidade inválida.")
    else:
        print("Produto não localizado.")

def visualizar_estoque(estoque):
    print("\n" + "="*40)
    print(f"{'PRODUTO':<20} | {'PREÇO':<10} | {'QTD'}")
    print("-" * 40)
    if not estoque:
        print("Estoque vazio.")
    else:
        for nome, info in estoque.items():
            print(f"{nome:<20} | R${info['preco']:>8.2f} | {info['quantidade']:>3}")
    print("="*40)

def excluir_produto(estoque):
    nome = input("\nNome do produto para excluir: ").strip()
    if nome in estoque:
        confirmar = input(f"Tem certeza que deseja remover {nome}? (s/n): ")
        if confirmar.lower() == 's':
            del estoque[nome]
            salvar_dados(estoque)
            print("Produto removido.")
    else:
        print("Produto não encontrado.")

def menu():
    estoque = carregar_dados()
    while True:
        print("\nSISTEMA DE GESTÃO - LOJA DE ELETRÔNICOS")
        print("1. Adicionar Produto")
        print("2. Atualizar Produto")
        print("3. Excluir Produto")
        print("4. Visualizar Estoque")
        print("5. Registrar Venda")
        print("6. Sair")
        
        opcao = input("\nSelecione uma opção: ")

        if opcao == '1': adicionar_produto(estoque)
        elif opcao == '2': atualizar_produto(estoque)
        elif opcao == '3': excluir_produto(estoque)
        elif opcao == '4': visualizar_estoque(estoque)
        elif opcao == '5': registrar_venda(estoque)
        elif opcao == '6': break
        else: print("Opção inválida!")

if __name__ == "__main__":
    menu()
