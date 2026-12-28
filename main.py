
from tarefas import GerenciadorTarefas

gerenciador = GerenciadorTarefas()

while True:
    print("\n===== TASKFLOW =====")
    print("1 - Cadastrar tarefa")
    print("2 - Listar tarefas")
    print("3 - Concluir tarefa")
    print("4 - Excluir tarefa")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Nome da tarefa: ")
        gerenciador.adicionar(titulo)
        print("Tarefa cadastrada!")

    elif opcao == "2":
        for tarefa in gerenciador.listar():
            print(tarefa)

    elif opcao == "3":
        id = int(input("ID da tarefa: "))
        print("Tarefa concluída!" if gerenciador.concluir(id)
              else "Tarefa não encontrada.")

    elif opcao == "4":
        id = int(input("ID da tarefa: "))
        print("Tarefa excluída!" if gerenciador.excluir(id)
              else "Tarefa não encontrada.")

    elif opcao == "5":
        print("Encerrando TaskFlow...")
        break

    else:
        print("Opção inválida!")
