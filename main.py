from conexao import encerrarConexao
from funcoes import (
    insertComprador,
    insertVendedor,
    insertProduto,
    insertCompra,
    insertFavorito,
    buscarComprador,
    buscarVendedor,
    buscarProduto,
    listarProdutos,
    listarFavoritos,
    listarCompras,
)

while True:
    print()
    print("--###### MENU NEO4J ############--")
    print("--## 1  - Inserir Comprador   ##--")
    print("--## 2  - Inserir Vendedor    ##--")
    print("--## 3  - Inserir Produto     ##--")
    print("--## 4  - Inserir Compra      ##--")
    print("--## 5  - Buscar Comprador    ##--")
    print("--## 6  - Buscar Vendedor     ##--")
    print("--## 7  - Buscar Produto      ##--")
    print("--## 8  - Listar Produtos     ##--")
    print("--## 9  - Listar Favoritos    ##--")
    print("--## 10 - Listar Compras      ##--")
    print("--## 11 - Inserir Favorito    ##--")
    print("--##############################--\n")

    menuKey = input(
        "Digite a opção desejada (para sair, digite 'sair'): "
    ).strip().lower()

    if menuKey == '1':
        insertComprador()
    elif menuKey == '2':
        insertVendedor()
    elif menuKey == '3':
        insertProduto()
    elif menuKey == '4':
        insertCompra()
    elif menuKey == '5':
        buscarComprador()
    elif menuKey == '6':
        buscarVendedor()
    elif menuKey == '7':
        buscarProduto()
    elif menuKey == '8':
        listarProdutos()
    elif menuKey == '9':
        listarFavoritos()
    elif menuKey == '10':
        listarCompras()
    elif menuKey == '11':
        insertFavorito()
    elif menuKey == 'sair':
        encerrarConexao()
        break
    else:
        print()
        print("--### Opção inválida! ###--")