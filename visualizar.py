import argparse
from gestor_tarefas import GestorTarefas

parser = argparse.ArgumentParser(
    description="Programa para visualizar uma tarefa"
)

parser.add_argument("id", type=int)

args = parser.parse_args()

gestor = GestorTarefas()
gestor.visualizar(args.id)
