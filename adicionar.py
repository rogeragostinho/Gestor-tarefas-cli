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

###
'''tasks = []
new_id = 0

try:
    with open("tarefas.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)

    new_id = max(
            (task["id"] for task in tasks), default=0
        ) + 1

except Exception as e:
    new_id = 1

new_task = Tarefa(new_id, args.titulo, args.descricao)
tasks.append(new_task.to_dict())

with open("tarefas.json", "w", encoding="utf-8") as file:
    json.dump(tasks, file, indent=4, ensure_ascii=False)

print("Tarefa adicionada")
'''
# TODO: tratamento de exceções; verificar se tarefa foi realmente adicionada com sucesso



