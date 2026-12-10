# modys

Um pacote Python em desenvolvimento com funções utilitárias para tarefas
repetitivas do dia a dia: manipulação de arquivos JSON e controle de saída no
terminal.

> **Status:** em desenvolvimento (versão inicial). Ainda não está publicado no
> PyPI nem tem estrutura de pacote instalável. Veja
> [Limitações](#limitações-conhecidas) e [Roadmap](#roadmap).

---

## Sumário

- [Instalação](#instalação)
- [Uso rápido](#uso-rápido)
- [Módulos](#módulos)
  - [`json_simplificado`](#json_simplificado)
  - [`tela`](#tela)
- [Estrutura do projeto](#estrutura-do-projeto)
- [Limitações conhecidas](#limitações-conhecidas)
- [Roadmap](#roadmap)
- [Testando as alterações](#testando-as-alterações)
- [Licença](#licença)

---

## Instalação

O projeto ainda não foi empacotado, então por enquanto o uso é copiando os
módulos para a pasta do seu projeto ou adicionando esta pasta ao `sys.path`.

Requisitos:

- Python 3.8+
- Nenhuma dependência externa (apenas a biblioteca padrão)

```python
import sys
sys.path.append("/caminho/para/pacote_modys")

import json_simplificado
import tela
```

---

## Uso rápido

```python
from json_simplificado import salvar_json, carregar_json, atualizar_json

salvar_json({"nome": "Pedro", "idade": 25}, "usuario")

dados = carregar_json("usuario")
print(dados)  # {'nome': 'Yan', 'idade': 25}

atualizar_json("usuario", "idade", 26)
```

```python
from tela import def_tela, limpar_tela

def_tela()
print("Isso aparece na tela")
print("Isso também")
limpar_tela()  # apaga o que foi impresso desde def_tela()
```

---

## Módulos

### `json_simplificado`

Módulo focado em facilitar o uso de JSON em Python, reduzindo o código
necessário para salvar e carregar listas e dicionários.

#### `salvar_json(dados, nome_arquivo)`

Salva `dados` (lista ou dicionário) em um arquivo JSON.

- Adiciona a extensão `.json` automaticamente, se ela não estiver presente.
- Usa `ensure_ascii=False`, então acentos e caracteres especiais são gravados
  como texto normal (ex.: `"maçã"` em vez de `"ma\u00e7\u00e3"`).
- Usa `indent=4`, deixando o arquivo legível.

```python
salvar_json([{"banana": 5}, {"maçã": 4}], "frutas")
# cria frutas.json no diretório atual
```

#### `carregar_json(nome_arquivo)`

Carrega o conteúdo de um arquivo JSON e retorna a lista ou o dicionário.

- Adiciona a extensão `.json` automaticamente, se necessário.
- O arquivo é procurado **no diretório do próprio módulo**
  (`json_simplificado.py`), não no diretório atual.
- Se o arquivo não existir, imprime uma mensagem de erro e retorna `None`.

```python
dados = carregar_json("frutas")

if dados is not None:
    print(dados)
```

#### `atualizar_json(nome_arquivo, chave, valor)`

Carrega o JSON, altera (ou cria) a chave `chave` com o valor `valor` e salva o
arquivo novamente.

```python
atualizar_json("usuario", "idade", 26)
# usuário passa a ter "idade": 26
```

> A função espera que o arquivo contenha um **dicionário**. Atualizar uma lista
> com uma chave de texto gera `TypeError`.

---

### `tela`

Módulo experimental para controlar a saída do terminal: define uma "área da
tela" e permite apagar tudo o que foi impresso dentro dela.

Funciona com sequências de escape ANSI (`\033[s` para salvar a posição do
cursor e `\033[u\033[J` para voltar e limpar a partir dela).

#### `def_tela()`

Marca o ponto atual do terminal como início da área.

#### `limpar_tela()`

Volta o cursor ao ponto marcado por `def_tela()` e apaga o conteúdo impresso a
partir dali.

```python
def_tela()
print("calculando...")
print("aguarde...")
limpar_tela()  # a mensagem some e o cursor volta para onde estava
```

> Útil para simular atualizações de uma única área, em vez de imprimir uma
> linha nova a cada atualização.
>
> **Atenção:** em terminais que não interpretam ANSI (como o console padrão do
> Windows em algumas versões) as funções apenas imprimem texto estranho.

---

## Estrutura do projeto

```
pacote_modys/
├── json_simplificado.py   # funções para salvar, carregar e atualizar JSON
├── tela.py                # controle de área/limpeza de saída no terminal
├── teste.json             # exemplo de JSON com dicionário
├── teste_lista.json       # exemplo de JSON com lista
├── .gitignore
└── README.md
```

Os arquivos `teste.json` e `teste_lista.json` são dados de exemplo usados
durante o desenvolvimento. Cada módulo também tem um bloco
`if __name__ == "__main__":` para testes rápidos.

---

## Limitações conhecidas

São pontos já identificados e que devem ser resolvidos conforme o projeto
evoluir:

1. **Não é um pacote instalável.** Falta `pyproject.toml`, um diretório com o
   nome do pacote e um `__init__.py`.
2. **Caminhos inconsistentes.** `salvar_json` grava no diretório atual, mas
   `carregar_json` lê do diretório do módulo. Isso surpreende quando o módulo é
   usado fora da pasta do projeto.
3. **Erros são impressos, não levantados.** `carregar_json` retorna `None` em
   caso de arquivo inexistente, o que pode causar `TypeError` em quem usa o
   retorno sem verificar.
4. **`atualizar_json` falha se o arquivo não existir** (recebe `None` de
   `carregar_json` e tenta indexá-lo).
5. **Sem testes automatizados** e sem verificação de tipos.
6. **`tela` depende de ANSI** e não funciona em todos os terminais.
7. **Nomes públicos e privados misturados**: `add_final` é auxiliar, mas fica
   exposta no módulo.

---

## Roadmap

Passos sugeridos para transformar o projeto em um pacote de verdade:

1. Reorganizar para o formato de pacote:

   ```
   pacote_modys/
   ├── modys/
   │   ├── __init__.py
   │   ├── json_simplificado.py
   │   └── tela.py
   ├── tests/
   │   └── test_json_simplificado.py
   ├── pyproject.toml
   └── README.md
   ```

2. Criar o `pyproject.toml` com metadados (nome, versão, autor, licença) e a
   configuração de build.
3. Padronizar o tratamento de caminhos: receber o caminho completo ou usar
   `pathlib`, sempre relativo ao diretório de quem chama.
4. Trocar `print` de erro por exceções (`FileNotFoundError`,
   `JSONDecodeError`) e documentá-las.
5. Renomear `add_final` para `_add_final` (ou `_garantir_extensao`).
6. Adicionar testes com `pytest` para cada função e os principais casos de
   erro.
7. Adicionar uma licença (MIT é uma opção simples) e o campo correspondente no
   `pyproject.toml`.
8. Publicar no PyPI (`python -m build` + `twine upload`), se for o objetivo.
9. Manter um `CHANGELOG.md` a partir da primeira versão publicada.

---

## Testando as alterações

Cada módulo pode ser executado diretamente para testar o que foi alterado:

```bash
python json_simplificado.py
```

O bloco de testes do final do arquivo carrega `teste_lista.json` e imprime o
conteúdo. Para testar o `tela.py`, importe as funções em um script ou no
interpretador interativo.

---

## Licença

Ainda não definida. Até que uma licença seja adicionada, o código não tem
permissão explícita de uso, cópia ou distribuição por terceiros.

## Autoria

Projeto idealizado e escrito por Yan, com apoio de IA usada como ferramenta de
consulta e revisão (pair programming). As decisões de escopo e implementação são
do autor; o código não foi gerado automaticamente por IA.

Este é um projeto de aprendizado e está em desenvolvimento.
