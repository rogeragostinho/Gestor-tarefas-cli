class Task():
    def __init__(self, id: int, title: str, description: str):
        self.id = id
        self.title = title
        self.description = description
        # TODO: adicionar os timestamps

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description
        }

    @classmethod
    def from_dict(cls, dados): # cls representa a própria classe
        return cls(
            dados["id"],
            dados["title"],
            dados["description"]
        )