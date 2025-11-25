import os

import os
from datetime import datetime

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def cadastrar(session, Pessoa):
    try:
        nome = input("Informe o nome: ").strip().title()
        genero = input("Informe o gênero: ").strip().lower()
        nascimento = input("Informe a data de nascimento (dd/mm/aaaa): ").strip()
        nascimento = datetime.strptime(nascimento, "%d/%m/%Y").date()
        email = input("Informe o e-mail: ").strip().lower()

        # filtra atributo email das pessoas que possuem mesmo e-mail informado
        pessoas = session.query(Pessoa).filter(Pessoa.email.like(email)).all()

        if email in [pessoa.email for pessoa in pessoas]:
            return "E-mail já cadastrado."
        else:
            # instancia do objeto
            nova_pessoa = Pessoa(
                nome=nome, 
                nascimento=nascimento,
                email=email,
                genero=genero
            )

            # insert into pessoa
            session.add(nova_pessoa)
            session.commit()

            return f"{nova_pessoa.nome} cadastrada com sucesso."

    except Exception as e:
        print(f"Não foi possível cadastrar. {e}.")

def listar(session, Pessoa):
    try:
        pessoas = session.query(Pessoa).all()

        print("Pessoas cadastradas:\n")
        for pessoa in pessoas:
            print(f"ID: {pessoa.id_pessoa}")
            print(f"Nome: {pessoa.nome}")
            print(f"E-mail: {pessoa.email}")
            print(f"Gênero: {pessoa.genero}")
            print(f"Data de nascimento: {pessoa.nascimento.strftime("%d/%m/%Y")}")
            print(f"\n{'-'*40}\n")
    except Exception as e:
        print(f"Não foi possível listar. {e}.")

def listar(session, Pessoa):
    """
    Lista todas as pessoas cadastradas no banco de dados.
    """
    try:
        # A consulta deve estar dentro do 'try'
        pessoas = session.query(Pessoa).all()

        if not pessoas:
            print("Não há pessoas cadastradas.")
            return # Sai da função se a lista estiver vazia

        print("Pessoas cadastradas:\n")
        
        # O loop 'for' DEVE ESTAR DENTRO DO BLOCO 'try'
        for pessoa in pessoas:
            # Todo o conteúdo do loop deve estar corretamente indentado
            print(f"ID: {pessoa.id_pessoa}")
            print(f"Nome: {pessoa.nome}")
            print(f"E-mail: {pessoa.email}")
            print(f"Gênero: {pessoa.genero}")
            # Garanta que a data seja formatada corretamente
            print(f"Data de nascimento: {pessoa.nascimento.strftime("%d/%m/%Y")}")
            print(f"\n{'-'*40}\n")
    
    # O 'except' deve estar no mesmo nível do 'try'
    except Exception as e:
        print(f"Não foi possível listar. Erro: {e}.")

# A função 'atualizar' (sem alterações, pois ela estava incompleta)
def atualizar(session, Pessoa):
    id_pessoa = ""
    email = ""
    novo_nome = ""
    novo_email = ""
    novo_nascimento = ""
    novo_genero = ""

    try:
        print("Escolha o campo que deseja pesquisar: ")
        print("1 - ID")
        print("2 - E-Mail")
        print("3 - retornar")
        opcao = input("opção desejada: ").strip()
        limpar()
        match opcao:
            case "1":
                id_pessoa = input("Informe o ID:").strip()
                Pessoa = session.query(Pessoa).filter_by(id_pessoa).fist()
            case "2":
                email = input("informe o email: ").strip().lower()
                Pessoa = session.query(Pessoa).filter_by(email=email).first()
            case "3":
                return
            case _:
                return "Opção inválida"

        if Pessoa:
            limpar()
            while True:
                print(f"ID {Pessoa.id_pessoa}")
                print("Qual campo deseja alterar:\n")
                print(f"1 - nome: {Pessoa.nome}")
                print(f"2 - E-mail: {Pessoa.email}")
                print(f"3 - data de nascimento: {Pessoa.nascimento}")
                print(f"4 - gênero: {Pessoa.genero}")
                print(f"5 - Finalizar")
                campo = input("Campo desejado: ").strip()
                limpar()
                match campo:
                    case "1":
                        novo_nome = input("informe o novo nome: ").strip().title()
                        continue
                    case "2":
                        novo_email = input("Informe o novo e-mail: ").strip().lower()
                        pessoas = session.query(Pessoa).filter(Pessoa.email == novo_email).all()
                        if email in [pessoa.email for pessoa in pessoas]:
                            print("e-mail ja cadastrado.")
                        continue
                    case "3":
                        novo_nascimento = input("informe a nova data de nascimento (dd/mm/aaaa):").strip()
                        continue
                    case "4":
                        novo_genero = input("Informe o novo gênero: ").strip().lower()
                        continue
                    case "5":
                        novo_nome = novo_nome if novo_nome != "" else Pessoa.nome
                        novo_email = novo_email if novo_email != "" else Pessoa.email
                        novo_nascimento = datetime.strptime(novo_nascimento, "%d/%m/%Y").date() if novo_nascimento != "" else Pessoa.nascimento
                        novo_genero = novo_genero if novo_genero != ""else Pessoa.genero
                        break
                    case _:
                        print("campo inexistente")
                        continue

            pessoas.nome = novo_nome
            pessoas.email = novo_email
            pessoas.nascimento = novo_nascimento
            pessoas.genero = novo_genero

            session.commit()

            return "Dados atualizados com sucesso meu patrão."
        else:
            return
            
    except Exception as e:
        print(f"Não foi possivel alterar os dados. {e}.")
    # O corpo da função precisa ser implementado aqui
    
    
      
    os.system("cls" if os.name == "nt" else "clear")