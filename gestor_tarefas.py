import json
from tarefa import Tarefa

class GestorTarefas:

    arquivo = "tarefas.json"

    def __init__(self) -> None:
        self.tarefas = []
        self.carregar_tarefas()

    def adicionar(self, titulo: str, descricao: str = "", concluido: bool = False) -> Tarefa:
        nova_tarefa = Tarefa(self.gerar_novo_id(), titulo, descricao, concluido)

        self.tarefas.append(nova_tarefa.to_dict())

        with open(self.arquivo, "w", encoding="utf-8") as file:
            json.dump(self.tarefas, file, indent=4, ensure_ascii=False)

        print("Tarefa adicionada")
        return nova_tarefa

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
        tarefa = self.buscar_por_id(tarefa_id)

        print(f"id: <{tarefa['tarefa_id']}>")
        print(f"titulo: <{tarefa['titulo']}>")
        print(f"descricao: <{tarefa['descricao']}>")
        print(f"concluido: <{"Sim" if tarefa['concluido'] else "Não"}>")

    def buscar_por_id(self, tarefa_id: int) -> dict:
        return next(
            (t for t in self.tarefas if t["tarefa_id"] == tarefa_id),
            None
        )

    def eliminar(self, tarefa_id: int) -> None:
        try:
            self.tarefas.remove(self.buscar_por_id(tarefa_id))
            self.atualizar_tarefas()
            print("Tarefa removida")
        except ValueError as e:
            print("Tarefa não encontrada")

    def atualizar_tarefas(self):
        with open(self.arquivo, "w", encoding="utf-8") as file:
            json.dump(self.tarefas, file, indent=4, ensure_ascii=False)

    def editar(self, id: int, titulo: str = "", descricao: str = "", concluido: bool = False) -> None:
        tarefa = self.buscar_por_id(id)

        if titulo: tarefa["titulo"] = titulo
        if descricao: tarefa["descricao"] = descricao
        if concluido: tarefa["concluido"] = concluido

        self.atualizar_tarefas()

    def concluir_tarefa(self, id: int) -> None:
        tarefa = self.buscar_por_id(id)

        if tarefa["concluido"]: return

        tarefa["concluido"] = True
        self.atualizar_tarefas()
