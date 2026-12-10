from gestor_tarefas import *

gestor = GestorTarefas()

for tarefa in gestor.listar_tarefas():
    print(tarefa)