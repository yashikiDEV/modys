import json
import os

#coloca .json automaticamnte
def add_final(nome_arquivo):
    if not nome_arquivo.endswith(".json"):
        return f"{nome_arquivo}.json"
    return nome_arquivo

# parte do pacote modys
#------------------------------------------------------------------------------
# modulo focado em facilitar o uso de json em python
#-----------------------------------------------------------------------------
# 2) funções para manipular arquivos json
# resumo: dados é o nome da sua lista ou dicionario que sera convertida e salva
# nome_arquivo é o nome que vai ser salvo o json.
# .json é colocado automaticamente

def salvar_json(dados, nome_arquivo):
    nome_arquivo = add_final(nome_arquivo)
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)

def carregar_json(nome_arquivo):
    nome_arquivo = add_final(nome_arquivo)

    diretorio = os.path.dirname(os.path.abspath(__file__))
    caminho = os.path.join(diretorio, nome_arquivo)
    
    try:
        with open(caminho, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        print(f'Erro: falha ao encontrar o arquivo {nome_arquivo}')
        
def atualizar_json(nome_arquivo, chave, valor):
    nome_arquivo = add_final(nome_arquivo)
    dados = carregar_json(nome_arquivo)
    dados[chave] = valor
    salvar_json(dados, nome_arquivo)

#-----------------------------------------------------------------------------
# Area de testes, rode diretamente o .py para testar suas alterações.
if __name__ == "__main__":

    teste = carregar_json('teste_lista')
    print(teste)
