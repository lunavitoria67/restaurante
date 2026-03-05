from modelos.restaurante import Restaurante

def mostrar_logo():
    print("""
          
     
╭━━━┳━━━┳━╮╱╭┳━━━┳━━━╮
┃╭━╮┃╭━━┫┃╰╮┃┃╭━╮┃╭━╮┃
┃╰━━┫╰━━┫╭╮╰╯┃┃╱┃┃┃╱╰╯
╰━━╮┃╭━━┫┃╰╮┃┃╰━╯┃┃╱╭╮
┃╰━╯┃╰━━┫┃╱┃┃┃╭━╮┃╰━╯┃
╰━━━┻━━━┻╯╱╰━┻╯╱╰┻━━━╯     
          
""")     
          
          
          
           

def exibir_menu():
    print("\n1 - Cadastrar restaurante")
    print("2 - Listar restaurantes")
    print("3 - Alternar estado do restaurante")
    print("4 - Sair")

def executar():
    while True:
        mostrar_logo()
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do restaurante: ")
            categoria = input("Categoria: ")
            Restaurante(nome, categoria)
            print("Restaurante cadastrado!")

        elif opcao == "2":
            Restaurante.listar_restaurantes()

        elif opcao == "3":
            nome = input("Nome do restaurante: ")
            for r in Restaurante.restaurantes:
                if r.nome == nome.title():
                    r.ativo = not r.ativo
                    print("Status alterado!")

        elif opcao == "4":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

executar()