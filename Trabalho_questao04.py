
#Função Cadastro de Contato
def cadastrar_contato(id):
    print("-"*50)
    print("-"*14 + "MENU CADASTRAR CONTATO" + "-"*14)
    print(f"Id do Contato: {id}")

    nome = input("Por favor entre com o nome do Contato: ")
    atividade = input("Por favor entre com a Atividade do Contato: ")
    telefone = input("Por favor entre com o telefone do contato: ")

    contato = {"id": id, "nome": nome, "atividade": atividade, "telefone": telefone}

    #copiar o dicionário para dentro da lista lista_contatos
    lista_contatos.append(contato.copy())

#Função consultar_contatos
def consultar_contatos( ):
    while True:
        print("-"*50)
        print("-"*14 + "MENU CONSULTAR CONTATOS" + "-"*14)
        print("Escolha a opção desejada")
        print("1 - Consultar todos os Contatos")
        print("2 - Consultar Contato por id")
        print("3 - Consultar Contato por Atividade")
        print("4 - Retornar")
        opcao = int(input(">> "))

        if opcao == 1:
            for contato in lista_contatos:
                print(f"id: {contato ["id"]}")
                print(f"nome: {contato ['nome']}")
                print(f"atividade: {contato ['atividade']}")
                print(f"telefone: {contato ['telefone']}")
                print(" "*50)

        elif opcao == 2:
            id_busca = int(input("Digite o id do Contato: "))
            for contato in lista_contatos:
                if contato["id"] == id_busca:
                    print(f"id: {contato["id"]}")
                    print(f"nome: {contato['nome']}")
                    print(f"atividade: {contato['atividade']}")
                    print(f"telefone: {contato['telefone']}")
                    print(" " * 50)

        elif opcao == 3:
            atividade_busca = input("Digite a Atividade do(s) Contato(s): ")
            for contato in lista_contatos:
                if contato["atividade"] == atividade_busca:
                    print(f"id: {contato["id"]}")
                    print(f"nome: {contato['nome']}")
                    print(f"atividade: {contato['atividade']}")
                    print(f"telefone: {contato['telefone']}")
                    print(" " * 50)

        elif opcao == 4:
            return lista_contatos

        elif opcao != 1 and opcao != 2 and opcao != 3 and opcao != 4:
            print("Opção Inválida")
            continue

#Função Remover Contato

def remover_contatos( ):
    while True:
        print("-"*50)
        print("-" * 14 + "MENU REMOVER CONTATO" + "-" * 14)

        try:
            id_remover = int(input("Digite o id do contato a ser removido: "))

        except ValueError:
            print("Digite um id válido")
            continue

        for contato in lista_contatos:
            if contato["id"] == id_remover:
                lista_contatos.remove(contato)
                print("Contato removido com sucesso!")
                return

        if id_remover != id:
            print("Id inválido")
            continue

#Programa Principal

#Lista de Contatos e id_global
id_global = 4189962
lista_contatos = [ ]

while True:
    print("Bem Vindo a Lista de Contatos da Cristiane Santos da Cunha")
    print("-"*60)
    print("-"*23 + "MENU PRINCIPAL" + "-"*23)
    print("Escolha a opção desejada")
    print("1 - Cadastrar Contato")
    print("2 - Consultar Contato(s)")
    print("3 - Remover Contato")
    print("4 - Sair")
    opcao = int(input(">> "))

    if opcao == 1:
        cadastrar_contato(id_global)
        id_global += 1
        continue

    elif opcao == 2:
        consultar_contatos( )

    elif opcao == 3:
        remover_contatos( )

    elif opcao == 4:
        print("Encerrando o programa")
        break

    else:
        opcao != 1 and opcao != 2 and opcao != 3 and opcao != 4
        print("Opção Inválida")







