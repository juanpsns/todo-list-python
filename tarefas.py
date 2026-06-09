import json

def salvar_tarefas():

    with open("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, indent=4, ensure_ascii=False)

def carregar_tarefas():

    global tarefas

    try:
        with open("dados.json", "r", encoding="utf-8") as arquivo:
            tarefas = json.load(arquivo)

    except FileNotFoundError:
        tarefas = []


tarefas = []
carregar_tarefas()

def adicionar_tarefa():
    tarefa = input("Digite a tarefa: ")

    tarefas.append({
        "nome": tarefa,
        "concluida": False
    })

    salvar_tarefas()

    print("Tarefa adicionada com sucesso!")


def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    print("\n===== TAREFAS =====")

    for indice, tarefa in enumerate(tarefas, start=1):

        status = "✓" if tarefa["concluida"] else "✗"

        print(f"{indice}. [{status}] {tarefa['nome']}")

def concluir_tarefa():


    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    listar_tarefas()

    try:
        indice = int(input("\nDigite o número da tarefa que deseja concluir: ")) - 1

        if 0 <= indice < len(tarefas):
            tarefas[indice]["concluida"] = True
            print("Tarefa concluída com sucesso!")
            salvar_tarefas()
        else:
            print("Número de tarefa inválido.")

    except ValueError:
        print("Digite apenas números.")


def remover_tarefa():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    listar_tarefas()

    try:
        indice = int(input("\nDigite o número da tarefa que deseja remover: ")) - 1

        if 0 <= indice < len(tarefas):

            tarefa_removida = tarefas.pop(indice)
            salvar_tarefas()

            print(f"Tarefa '{tarefa_removida['nome']}' removida com sucesso!")

        else:
            print("Número de tarefa inválido.")

    except ValueError:
        print("Digite apenas números.")

def delete_all():

    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return

    listar_tarefas()

    confirmacao = input("\nTem certeza que deseja apagar todas as tarefas? (s/n): ").lower()

    if confirmacao == "s":
        tarefas.clear()
        salvar_tarefas()
        print("Todas as tarefas foram removidas.")
    else:
        print("Operação cancelada.")
