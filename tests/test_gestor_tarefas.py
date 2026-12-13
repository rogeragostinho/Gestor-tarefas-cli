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

        self.assertEqual(len(gestor.tarefas), 1)
        self.assertEqual(gestor.tarefas[0]["tarefa_id"], tarefa.tarefa_id)
        self.assertEqual(gestor.tarefas[0]["titulo"], "Estudar Python")
        self.assertEqual(gestor.tarefas[0]["descricao"], "Estudar unittes")

    def test_excluir_tarefa(self):
        gestor = GestorTarefas()
        gestor.tarefas = []

        tarefa = gestor.adicionar("Estudar Python", "Estudar unittest")
        gestor.eliminar(tarefa.tarefa_id)

        self.assertEqual(len(gestor.tarefas), 0)

    def test_concluir_tarefa(self):
        gestor = GestorTarefas()
        gestor.tarefas = []

        tarefa = gestor.adicionar("Estudar Python", "Estudar unittest")
        gestor.concluir_tarefa(tarefa.tarefa_id)

        self.assertEqual(len(gestor.tarefas), 1)
        self.assertTrue(gestor.tarefas[0]["concluido"])

    def test_buscar_por_id(self):
        gestor = GestorTarefas()
        gestor.tarefas = []

        tarefa = gestor.adicionar("Estudar Python", "Estudar unittest")

        self.assertEqual(len(gestor.tarefas), 1)
        self.assertEqual(gestor.buscar_por_id(tarefa.tarefa_id)["titulo"], tarefa.titulo)

    def test_carregar_tarefas(self):
        gestor = GestorTarefas()
        gestor.tarefas = []

        gestor.adicionar("Estudar Python", "Estudar unittest")
        gestor.tarefas = []
        gestor.carregar_tarefas()

        self.assertTrue(len(gestor.tarefas) > 0)
        self.assertEqual(len(gestor.tarefas), 1)
        self.assertEqual(gestor.tarefas[0]["titulo"], "Estudar Python")

    def test_gerar_novo_id(self):
        gestor = GestorTarefas()
        gestor.tarefas = []

        tarefa = gestor.adicionar("Estudar Python", "Estudar unittest")

        self.assertEqual(len(gestor.tarefas), 1)
        self.assertEqual(gestor.gerar_novo_id(), tarefa.tarefa_id + 1)


if __name__ == '__main__':
    unittest.main()