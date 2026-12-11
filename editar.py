import argparse
from gestor_tarefas import GestorTarefas

parser = argparse.ArgumentParser(
    description="Programa para editar uma tarefa"
)

parser.add_argument("id", type=int, help="id")
parser.add_argument("--titulo", type=str)
parser.add_argument("--descricao", type=str, default="")
parser.add_argument("--concluida", type=bool, default=False)

args = parser.parse_args()
gestor = GestorTarefas()
gestor.editar(args.id, args.titulo, args.descricao, args.concluida)