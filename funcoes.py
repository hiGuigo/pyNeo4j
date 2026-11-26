import uuid
from decimal import Decimal
from conexao import session

# INSERT
def insertComprador():
    print("\n#### INSERT COMPRADOR ####")

    nome = input("Digite o nome do comprador: ").strip()
    email = input("Digite o e-mail do comprador: ").strip()

    resultado = session.run("""
        MATCH (c:Comprador {email: $email})
        RETURN c
    """, email=email).single()

    if resultado:
        print("Já existe um comprador com esse e-mail.")
        return

    session.run("""
        CREATE (c:Comprador {
            nome: $nome,
            email: $email
        })
    """, nome=nome, email=email)

    print("Comprador inserido:", nome)

def insertVendedor():
    print("\n#### INSERT VENDEDOR ####")

    nome = input("Digite o nome do vendedor: ").strip()
    email = input("Digite o e-mail do vendedor: ").strip()

    resultado = session.run("""
        MATCH (v:Vendedor {email: $email})
        RETURN v
    """, email=email).single()

    if resultado:
        print("Já existe um vendedor com esse e-mail.")
        return

    session.run("""
        CREATE (v:Vendedor {
            nome: $nome,
            email: $email
        })
    """, nome=nome, email=email)

    print("Vendedor inserido:", nome)

def insertProduto():
    print("\n#### INSERT PRODUTO ####")

    nome = input("Digite o nome do produto: ").strip()

    preco = float(
        Decimal(input("Digite o preço do produto: ")
        .strip().replace(",", "."))
    )

    vendedor = input("Digite o e-mail do vendedor: ").strip()

    vendedor_existente = session.run("""
        MATCH (v:Vendedor {email: $email})
        RETURN v
    """, email=vendedor).single()

    if not vendedor_existente:
        print("Vendedor não encontrado.")
        return

    produto_id = str(uuid.uuid4())

    session.run("""
        MATCH (v:Vendedor {email: $vendedor})
        CREATE (p:Produto {
            id: $id,
            nome: $nome,
            preco: $preco
        })
        CREATE (p)-[:VENDIDO_POR]->(v)
    """,
        id=produto_id,
        nome=nome,
        preco=preco,
        vendedor=vendedor
    )

    print("Produto inserido:", nome)
    print("ID do produto:", produto_id)

def insertFavorito():
    print("\n#### INSERIR FAVORITO ####")

    comprador = input("Digite o e-mail do comprador: ").strip()

    try:
        produto = str(uuid.UUID(
            input("Digite o ID do produto: ").strip()
        ))
    except ValueError:
        print("ID do produto inválido.")
        return

    comprador_existente = session.run("""
        MATCH (c:Comprador {email: $email})
        RETURN c
    """, email=comprador).single()

    if not comprador_existente:
        print("Comprador não encontrado.")
        return

    produto_existente = session.run("""
        MATCH (p:Produto {id: $id})
        RETURN p
    """, id=produto).single()

    if not produto_existente:
        print("Produto não encontrado.")
        return

    favorito_existente = session.run("""
        MATCH (c:Comprador {email: $email})
              -[:FAVORITA]->
              (p:Produto {id: $id})
        RETURN p
    """, email=comprador, id=produto).single()

    if favorito_existente:
        print("Esse produto já está nos favoritos.")
        return

    session.run("""
        MATCH (c:Comprador {email: $email})
        MATCH (p:Produto {id: $id})
        CREATE (c)-[:FAVORITA]->(p)
    """, email=comprador, id=produto)

    print("Produto adicionado aos favoritos!")

def insertCompra():
    print("\n#### INSERT COMPRA ####")

    comprador = input("Digite o e-mail do comprador: ").strip()

    try:
        produto = str(uuid.UUID(
            input("Digite o id do produto: ").strip()
        ))
    except ValueError:
        print("ID do produto inválido.")
        return

    pagamento = input(
        "Digite a forma de pagamento (PIX/CARTÃO): "
    ).strip().upper()

    if pagamento not in ["PIX", "CARTÃO"]:
            print("Forma de pagamento inválida.")
            return

    comprador_existente = session.run("""
        MATCH (c:Comprador {email: $email})
        RETURN c
    """, email=comprador).single()

    if not comprador_existente:
                print("Comprador não encontrado.")
                return

    produto_existente = session.run("""
        MATCH (p:Produto {id: $id})
        RETURN p
    """, id=produto).single()

    if not produto_existente:
                print("Produto não encontrado.")
                return

    compra_id = str(uuid.uuid4())

    session.run("""
        MATCH (c:Comprador {email: $comprador})
        MATCH (p:Produto {id: $produto})
        CREATE (c)-[:COMPROU {
            id: $compra_id,
            pagamento: $pagamento
        }]->(p)
    """,
        compra_id=compra_id,
        comprador=comprador,
        produto=produto,
        pagamento=pagamento
    )

    print("Compra inserida com sucesso!")

# SELECT
def listarProdutos(pesquisar=True):
    print("\n#### PESQUISAR PRODUTOS ####")

    if pesquisar:
        nome = input(
            "Digite o nome do produto (Enter para listar todos): "
        ).strip()
    else:
        nome = ""

    if nome:
        produtos = session.run("""
            MATCH (p:Produto {nome: $nome})
            OPTIONAL MATCH (p)-[:VENDIDO_POR]->(v:Vendedor)
            RETURN p.id AS id,
                   p.nome AS nome,
                   p.preco AS preco,
                   v.email AS vendedor_email
        """, nome=nome).data()
    else:
        produtos = session.run("""
            MATCH (p:Produto)
            OPTIONAL MATCH (p)-[:VENDIDO_POR]->(v:Vendedor)
            RETURN p.id AS id,
                   p.nome AS nome,
                   p.preco AS preco,
                   v.email AS vendedor_email
        """).data()

    if not produtos:
        print("Nenhum produto encontrado.")
        return []

    for i, produto in enumerate(produtos):
        print(f"\nProduto nº {i}")
        print(f"ID: {produto['id']}")
        print(f"Nome: {produto['nome']}")
        print(f"Preço: R$ {produto['preco']}")
        print(f"Vendedor: {produto['vendedor_email']}")

    return produtos

def buscarComprador():
    email = input("Digite o e-mail do comprador: ").strip()

    comprador = session.run("""
        MATCH (c:Comprador {email: $email})
        RETURN c.nome AS nome,
               c.email AS email
    """, {"email": email}).single()

    if not comprador:
        print("Comprador não encontrado.")
        return

    print("\nComprador encontrado:")
    print(f"Nome: {comprador['nome']}")
    print(f"E-mail: {comprador['email']}")

    return comprador

def listarFavoritos():
    email = input("Digite o e-mail do comprador: ").strip()

    favoritos = session.run("""
        MATCH (c:Comprador {email: $email})
        OPTIONAL MATCH (c)-[:FAVORITA]->(p:Produto)
        RETURN p.id AS id,
               p.nome AS nome,
               p.preco AS preco
    """, email=email).data()

    favoritos = [f for f in favoritos if f["id"] is not None]

    for i, favorito in enumerate(favoritos):
        print("-----")
        print(f"Produto nº {i}")
        print(f"Nome: {favorito['nome']}")
        print(f"Preço: R$ {favorito['preco']}")

    return favoritos

def buscarVendedor():
    email = input("Digite o e-mail do vendedor: ").strip()

    vendedor = session.run("""
        MATCH (v:Vendedor {email: $email})
        RETURN v.nome AS nome,
               v.email AS email
    """, email=email).single()

    if not vendedor:
        print("Vendedor não encontrado.")
        return

    print("\nVendedor encontrado:")
    print(f"Nome: {vendedor['nome']}")
    print(f"E-mail: {vendedor['email']}")

    return vendedor

def buscarProduto():
    id = input("Digite o ID do produto: ").strip()

    produto = session.run("""
        MATCH (p:Produto {id: $id})
        RETURN p.nome AS nome,
               p.preco AS preco
    """, id=id).single()

    if not produto:
        print("Produto não encontrado.")
        return

    print("\nProduto encontrado:")
    print(f"Nome: {produto['nome']}")
    print(f"Preço: {produto['preco']}")

    return produto

def listarCompras():
    compras = session.run("""
        MATCH (c:Comprador)-[compra:COMPROU]->(p:Produto)
        RETURN compra.id AS id,
               c.email AS comprador_email,
               p.id AS produto_id,
               compra.pagamento AS pagamento
    """).data()

    if not compras:
        print("Nenhuma compra cadastrada.")
        return []

    print("\nCompras registradas:")
    print("------------------------------")

    for i, compra in enumerate(compras):
        print(f"Compra nº {i}")
        print(f"ID: {compra['id']}")
        print(f"Comprador: {compra['comprador_email']}")
        print(f"Produto ID: {compra['produto_id']}")
        print(f"Pagamento: {compra['pagamento']}")
        print("------------------------------")

    return compras
