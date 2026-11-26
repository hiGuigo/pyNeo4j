## *Projeto desenvolvido utilizando Docker, Python e Neo4j*

### Especificações
- python 3.12
- docker

### Manual do usuário
1.  Criar e iniciar o container do Neo4j: 
    ```bash
        docker run \
        --name neo4j-local \
        -p 7474:7474 \
        -p 7687:7687 \
        -e NEO4J_AUTH=neo4j/senhaNeo4j \
        -v neo4j_data:/data \
        -d neo4j:latest
    ```
    Obs.: o usuário inicial deve ser “neo4j” e a senha precisa ser
    diferente de “neo4j”.

    Obs. 2: a interface web do Neo4j no navegador fica disponível em: http://localhost:7474
    
2. Gerar o arquivo *.env*: `cp .env.example .env`.

3. Preencher no arquivo *.env* as variáveis `NEO4J_USERNAME` e `NEO4J_PASSWORD`.

4. Criar e ativar o ambiente virtual: `python3 -m venv .venv` -> `source .venv/bin/activate`

5. Instalar as bibliotecas necessárias: `pip install -r requirements.txt`

6. Executar o arquivo *main.py*: `python3 main.py`

