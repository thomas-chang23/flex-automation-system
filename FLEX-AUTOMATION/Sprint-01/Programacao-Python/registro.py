# Sistema básico de cadastro de usuários

usuarios = []


def cadastrar_usuario():
    print("\n--- CADASTRO DE USUÁRIO ---")

    nome = input("Digite o nome: ")
    email = input("Digite o e-mail: ")
    telefone = input("Digite o telefone: ")

    print("\nEscolha o tipo de usuário:")
    print("1 - Cliente Final")
    print("2 - Arquiteto")
    print("3 - Instalador")
    print("4 - Flex")

    opcao_perfil = input("Digite uma opção: ")

    if opcao_perfil == "1":
        perfil = "Cliente Final"

    elif opcao_perfil == "2":
        perfil = "Arquiteto"

    elif opcao_perfil == "3":
        perfil = "Instalador"

    elif opcao_perfil == "4":
        perfil = "Flex"

    else:
        print("Opção inválida.")
        return

    usuario = {
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "perfil": perfil
    }

    usuarios.append(usuario)

    print("\nUsuário cadastrado com sucesso!")


def listar_usuarios():
    print("\n--- USUÁRIOS CADASTRADOS ---")

    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
        return

    contador = 1

    for usuario in usuarios:
        print("\nUsuário", contador)
        print("Nome:", usuario["nome"])
        print("E-mail:", usuario["email"])
        print("Telefone:", usuario["telefone"])
        print("Perfil:", usuario["perfil"])

        contador = contador + 1


def buscar_usuario():
    print("\n--- BUSCAR USUÁRIO ---")

    email_busca = input("Digite o e-mail do usuário: ")

    usuario_encontrado = False

    for usuario in usuarios:
        if usuario["email"] == email_busca:
            print("\nUsuário encontrado:")
            print("Nome:", usuario["nome"])
            print("E-mail:", usuario["email"])
            print("Telefone:", usuario["telefone"])
            print("Perfil:", usuario["perfil"])

            usuario_encontrado = True

    if usuario_encontrado == False:
        print("Usuário não encontrado.")


while True:
    print("\n============================")
    print("       LOBAL TECH")
    print("============================")
    print("1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("3 - Buscar usuário")
    print("4 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        cadastrar_usuario()

    elif opcao == "2":
        listar_usuarios()

    elif opcao == "3":
        buscar_usuario()

    elif opcao == "4":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")