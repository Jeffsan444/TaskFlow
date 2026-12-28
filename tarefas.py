
class GerenciadorTarefas:

    def __init__(self):
        self.tarefas = []

    def adicionar(self, titulo):
        tarefa = {
            "id": len(self.tarefas) + 1,
            "titulo": titulo,
            "status": "A Fazer"
        }
        self.tarefas.append(tarefa)
        return tarefa

    def listar(self):
        return self.tarefas

    def concluir(self, id):
        for tarefa in self.tarefas:
            if tarefa["id"] == id:
                tarefa["status"] = "Concluído"
                return True
        return False

    def excluir(self, id):
        for tarefa in self.tarefas:
            if tarefa["id"] == id:
                self.tarefas.remove(tarefa)
                return True
        return False
