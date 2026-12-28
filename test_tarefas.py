import unittest
from tarefas import GerenciadorTarefas


class TestGerenciadorTarefas(unittest.TestCase):
    def setUp(self):
        self.gerenciador = GerenciadorTarefas()

    def test_adicionar_tarefa(self):
        tarefa = self.gerenciador.adicionar("Estudar Python")
        self.assertEqual(tarefa["titulo"], "Estudar Python")
        self.assertEqual(tarefa["status"], "A Fazer")

    def test_listar_tarefas(self):
        self.gerenciador.adicionar("Criar sistema")
        self.assertEqual(len(self.gerenciador.listar()), 1)

    def test_concluir_tarefa(self):
        self.gerenciador.adicionar("Testar sistema")
        resultado = self.gerenciador.concluir(1)
        self.assertTrue(resultado)
        self.assertEqual(self.gerenciador.listar()[0]["status"], "Concluído")

    def test_excluir_tarefa(self):
        self.gerenciador.adicionar("Excluir tarefa")
        resultado = self.gerenciador.excluir(1)
        self.assertTrue(resultado)
        self.assertEqual(len(self.gerenciador.listar()), 0)

    def test_tarefa_inexistente(self):
        self.assertFalse(self.gerenciador.concluir(99))
        self.assertFalse(self.gerenciador.excluir(99))


if __name__ == "__main__":
    unittest.main()