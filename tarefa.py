import json

class Tarefa:

    arquivo = "tarefas.json"

    def __init__(self, tarefa_id: int, titulo: str, descricao: str = "", concluido: bool = False):
        self.tarefa_id = tarefa_id
        self.titulo = titulo
        self.descricao = descricao
        self.concluido = concluido
        # TODO: adicionar os timestamps

    def to_dict(self):
        return {
            "tarefa_id": self.tarefa_id,
            "titulo": self.titulo,
            "descricao": self.descricao,
            "concluido": self.concluido
        }

    @classmethod
    def from_dict(cls, dados): # cls representa a própria classe
        return cls(
            dados["tarefa_id"],
            dados["titulo"],
            dados["descricao"],
            dados.get("concluido")
        )