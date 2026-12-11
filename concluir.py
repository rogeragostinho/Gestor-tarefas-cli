import argparse
from gestor_tarefas import GestorTarefas

parser = argparse.ArgumentParser(
    description="Programa para editar uma tarefa"
)

parser.add_argument("id", type=int, help="id")

args = parser.parse_args()
gestor = GestorTarefas()
gestor.concluir_tarefa(args.id)