# Gestor de Tarefas CLI

Um pequeno gestor de tarefas desenvolvido em Python, com interação através da linha de comandos (CLI).

Este projeto foi desenvolvido principalmente como exercício prático de aprendizagem, com o objetivo de praticar conceitos de Python, programação orientada a objetos, manipulação de ficheiros JSON, processamento de argumentos com `argparse` e testes automatizados com `unittest`.

Não pretende ser uma aplicação completa ou sofisticada, mas sim um projeto simples para consolidar conhecimentos e ganhar experiência prática com Python.

## Funcionalidades

- **Adicionar tarefas:** criar tarefas com título e descrição.
- **Listar tarefas:** apresentar todas as tarefas registadas.
- **Visualizar tarefas:** consultar os detalhes de uma tarefa através do seu ID.
- **Editar tarefas:** atualizar os dados de uma tarefa.
- **Concluir tarefas:** marcar tarefas como concluídas.
- **Eliminar tarefas:** remover tarefas através do seu ID.
- **Persistência de dados:** guardar e carregar tarefas através de um ficheiro JSON.

## Tecnologias e conceitos utilizados

- Python
- Programação Orientada a Objetos (POO)
- JSON para armazenamento de dados
- `argparse` para processamento de argumentos da linha de comandos
- `unittest` para testes automatizados

## Estrutura do projeto

```text
Gestor_de_tarefas_cli/
│
├── adicionar.py
├── concluir.py
├── editar.py
├── eliminar.py
├── listar.py
├── visualizar.py
├── tarefa.py
├── gestor_tarefas.py
├── main.py
├── tarefas.json
│
└── tests/
    ├── __init__.py
    └── test_gestor_tarefas.py
```

## Como executar

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
```

### 2. Entrar no diretório

```bash
cd Gestor_de_tarefas_cli
```

### 3. Utilizar a aplicação

Cada operação possui o seu próprio ficheiro Python e pode ser executada através do terminal.

**Adicionar uma tarefa**

```bash
python adicionar.py "Estudar Python" --descricao "Estudar testes automatizados"
```

Para adicionar uma tarefa diretamente como concluída, utiliza o parâmetro `--concluida`:

```bash
python adicionar.py "Estudar Python" --descricao "Estudar testes automatizados" --concluida
```

**Listar tarefas**

```bash
python listar.py
```

**Visualizar uma tarefa**

```bash
python visualizar.py 1
```

**Editar uma tarefa**

```bash
python editar.py 1 --titulo "Aprender Python" --descricao "Praticar unittest"
```

**Concluir uma tarefa**

```bash
python concluir.py 1
```

**Eliminar uma tarefa**

```bash
python eliminar.py 1
```

### Parâmetros disponíveis

| Operação | Parâmetros |
|---|---|
| Adicionar | `titulo`, `--descricao`, `--concluida` |
| Listar | Nenhum |
| Visualizar | `id` |
| Editar | `id`, `--titulo`, `--descricao`, `--concluida` |
| Concluir | `id` |
| Eliminar | `id` |

O parâmetro `--concluida` é opcional. Quando utilizado, assume o valor `True`; caso contrário, o valor predefinido é `False`.

## Testes automatizados

O projeto utiliza a biblioteca `unittest` para testar as principais funcionalidades do gestor de tarefas.

Para executar os testes:

```bash
python -m unittest discover -s tests -v
```

## Armazenamento de dados

As tarefas são armazenadas localmente no ficheiro `tarefas.json`, permitindo que os dados sejam preservados entre diferentes execuções da aplicação.

---

**Nota:** Este é um projeto pessoal de aprendizagem, desenvolvido com o propósito de praticar Python e explorar alguns conceitos fundamentais do desenvolvimento de software. Está sujeito a melhorias e alterações à medida que os conhecimentos forem evoluindo.