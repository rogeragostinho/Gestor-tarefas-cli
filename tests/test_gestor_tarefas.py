import unittest

from gestor_tarefas import GestorTarefas


class TestGestorTarefas(unittest.TestCase):
    def test_adicionar_tarefa(self):
        # 1 - Preparar os dados (Arrange)
        gestor = GestorTarefas()
        gestor.tarefas = []

        # 2 - Executar a função (Act)
        gestor.adicionar("Estudar Python", "Estudar unittest")

        # 3 - Verificar o resultado (Assert)
        self.assertEqual(len(gestor.tarefas), 1)
        self.assertEqual(gestor.tarefas[0]["titulo"], "Estudar Python")
        self.assertEqual(gestor.tarefas[0]["descricao"], "Estudar unittest")

        # TODO: usar um diretorio temporário

    def test_editar_tarefa(self):
        gestor = GestorTarefas()
        gestor.tarefas = []

        tarefa = gestor.adicionar("Estudar Python", "Estudar unittest")
        gestor.editar(tarefa.tarefa_id, "Estudar Python", "Estudar unittes")

        # 3 - Verificar o resultado (Assert)
        self.assertEqual(len(gestor.tarefas), 1)
        self.assertEqual(gestor.tarefas[0]["tarefa_id"], tarefa.tarefa_id)
        self.assertEqual(gestor.tarefas[0]["titulo"], "Estudar Python")
        self.assertEqual(gestor.tarefas[0]["descricao"], "Estudar unittes")


if __name__ == '__main__':
    unittest.main()