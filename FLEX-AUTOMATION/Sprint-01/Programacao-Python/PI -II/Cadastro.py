import re
import json
import hashlib

ARQUIVO = "clientes.json"


def validar_cpf(cpf):
    cpf = re.sub(r'\D', '', cpf)

    if len(cpf) != 11:
        return False

    if cpf == cpf[0] * 11:
        return False

    soma = 0
    for i in range(9):
        soma += int(cpf[i]) * (10 - i)

    resto = (soma * 10) % 11
    if resto == 10:
        resto = 0

    if resto != int(cpf[9]):
        return False

    soma = 0
    for i in range(10):
        soma += int(cpf[i]) * (11 - i)

    resto = (soma * 10) % 11
    if resto == 10:
        resto = 0

    if resto != int(cpf[10]):
        return False

    return True


def validar_cnpj(cnpj):
    cnpj = re.sub(r'\D', '', cnpj)

    if len(cnpj) != 14:
        return False

    if cnpj == cnpj[0] * 14:
        return False

    pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

    soma = 0
    for i in range(12):
        soma += int(cnpj[i]) * pesos1[i]

    resto = soma % 11

    if resto < 2:
        digito1 = 0
    else:
        digito1 = 11 - resto

    pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

    soma = 0
    for i in range(13):
        if i < 12:
            soma += int(cnpj[i]) * pesos2[i]
        else:
            soma += digito1 * pesos2[i]

    resto = soma % 11

    if resto < 2:
        digito2 = 0
    else:
        digito2 = 11 - resto

    return int(cnpj[12]) == digito1 and int(cnpj[13]) == digito2


def validar_email(email):
    padrao = r'^[\w.-]+@[\w.-]+\.\w+$'
    return re.match(padrao, email) is not None


def validar_senha(senha):
    if len(senha) != 8:
        return False

    if not re.search(r'[A-Z]', senha):
        return False

    if not re.search(r'[a-z]', senha):
        return False

    if not re.search(r'[0-9]', senha):
        return False

    return True


def gerar_hash(senha):
    return hashlib.sha256(senha.encode()).hexdigest()


def carregar_clientes():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except:
        return []


def salvar_clientes(clientes):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(clientes, arquivo, indent=4)


def cadastrar_cliente(clientes):

    print("\n===== CADASTRO =====")

    print("1 - Pessoa Física")
    print("2 - Pessoa Jurídica")

    tipo = input("Escolha: ")

    while tipo != "1" and tipo != "2":
        print("Opção inválida.")
        tipo = input("Escolha: ")

    nome = input("Nome: ")

    if tipo == "1":

        documento = input("CPF: ")

        while not validar_cpf(documento):
            print("CPF inválido.")
            documento = input("CPF: ")

        tipo_documento = "CPF"

    else:

        documento = input("CNPJ: ")

        while not validar_cnpj(documento):
            print("CNPJ inválido.")
            documento = input("CNPJ: ")

        tipo_documento = "CNPJ"

    documento = re.sub(r'\D', '', documento)

    for cliente in clientes:
        if cliente["documento"] == documento:
            print("Esse documento já está cadastrado.")
            return

    email = input("E-mail: ")

    while not validar_email(email):
        print("E-mail inválido.")
        email = input("E-mail: ")

    for cliente in clientes:
        if cliente["email"].lower() == email.lower():
            print("Esse e-mail já está cadastrado.")
            return

    senha = input("Senha: ")

    while not validar_senha(senha):
        print("A senha precisa ter 8 caracteres, uma letra maiúscula,")
        print("uma letra minúscula e um número.")
        senha = input("Senha: ")

    cliente = {
        "nome": nome,
        "tipo_documento": tipo_documento,
        "documento": documento,
        "email": email,
        "senha": gerar_hash(senha)
    }

    clientes.append(cliente)

    salvar_clientes(clientes)

    print("Cliente cadastrado com sucesso!")


def listar_clientes(clientes):

    print("\n===== CLIENTES =====")

    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
        return

    for i, cliente in enumerate(clientes):
        print("\nCliente", i + 1)
        print("Nome:", cliente["nome"])
        print(cliente["tipo_documento"] + ":", cliente["documento"])
        print("E-mail:", cliente["email"])


def remover_cliente(clientes):

    print("\n===== REMOVER CLIENTE =====")

    identificador = input("Digite o CPF, CNPJ ou e-mail: ")

    cliente_encontrado = None

    for cliente in clientes:

        documento = re.sub(r'\D', '', identificador)

        if cliente["documento"] == documento:
            cliente_encontrado = cliente

        elif cliente["email"].lower() == identificador.lower():
            cliente_encontrado = cliente

    if cliente_encontrado is None:
        print("Cliente não encontrado.")
        return

    senha = input("Digite a senha: ")

    if gerar_hash(senha) == cliente_encontrado["senha"]:
        clientes.remove(cliente_encontrado)
        salvar_clientes(clientes)
        print("Cliente removido com sucesso.")
    else:
        print("Senha incorreta.")


def menu():

    clientes = carregar_clientes()

    while True:

        print("\n===== MENU =====")
        print("1 - Cadastrar cliente")
        print("2 - Listar clientes")
        print("3 - Remover cliente")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_cliente(clientes)

        elif opcao == "2":
            listar_clientes(clientes)

        elif opcao == "3":
            remover_cliente(clientes)

        elif opcao == "4":
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida.")


menu()