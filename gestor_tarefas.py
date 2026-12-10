import json
from tarefa import Tarefa

class GestorTarefas:

    arquivo = "tarefas.json"

    def __init__(self) -> None:
        self.tarefas = []
        self.carregar_tarefas()

    def adicionar(self, titulo: str, descricao: str = "", concluido: bool = False) -> None:
        nova_tarefa = Tarefa(self.gerar_novo_id(), titulo, descricao, concluido)

        self.tarefas.append(nova_tarefa.to_dict())

        with open(self.arquivo, "w", encoding="utf-8") as file:
            json.dump(self.tarefas, file, indent=4, ensure_ascii=False)

        print("Tarefa adicionada")

    def gerar_novo_id(self) -> int:
        return max(
            (tarefa["tarefa_id"] for tarefa in self.tarefas), default=0
        ) + 1

    def carregar_tarefas(self) -> None:
        try:
            with open(self.arquivo, "r", encoding="utf-8") as file:
                self.tarefas = json.load(file)
        except FileNotFoundError:
            self.tarefas = []

    def listar_tarefas(self) -> list:
        return self.tarefas

    def visualizar(self, tarefa_id: int):
        tarefa = next(
            (t for t in self.tarefas if t["tarefa_id"] == tarefa_id),
            None
        )

        print(f"id: <{tarefa['tarefa_id']}>")
        print(f"titulo: <{tarefa['titulo']}>")
        print(f"descricao: <{tarefa['descricao']}>")
        print(f"concluido: <{"Sim" if tarefa['concluido'] else "Não"}>")