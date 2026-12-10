import argparse
from gestor_tarefas import GestorTarefas

parser = argparse.ArgumentParser(
    description="Programa para adicionar uma nova tarefa"
)

parser.add_argument("titulo", type=str)
parser.add_argument("--descricao", type=str, default="")

args = parser.parse_args()
gestor = GestorTarefas()
gestor.adicionar(args.titulo, args.descricao)