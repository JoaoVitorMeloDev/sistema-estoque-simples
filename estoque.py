Implementação em Python
estoque = []
def cadastrar_produto():
 nome = input("Digite o nome do produto: ")
 quantidade = int(input("Digite a quantidade: "))
 preco = float(input("Digite o preço: "))
 produto = {
 "nome": nome,
 "quantidade": quantidade,
 "preco": preco
 }
 estoque.append(produto)
 print("Produto cadastrado com sucesso!\n")
def listar_produtos():
 if len(estoque) == 0:
 print("Estoque vazio.\n")
 else:
 print("\nLista de Produtos:")
 for produto in estoque:
 print(produto)
 print()
def buscar_produto(nome):
 for produto in estoque:
 if produto["nome"] == nome:
 print(produto)
 return
 print("Produto não encontrado.\n")
while True:
 print("1 - Cadastrar Produto")
 print("2 - Listar Produtos")
 print("3 - Buscar Produto")
 print("0 - Sair")
 opcao = input("Escolha uma opção: ")
 if opcao == "1":
 cadastrar_produto()
 elif opcao == "2":
 listar_produtos()
 elif opcao == "3":
 nome = input("Digite o nome do produto: ")
 buscar_produto(nome)
 elif opcao == "0":
 print("Encerrando sistema...")
 break
 else:
 print("Opção inválida.\n")