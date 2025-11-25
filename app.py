import os

def exibir_nome_programa():
    print('Sabor Express\n')

def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    os.system('cls')
    print('Encerrando app...\n')

def escolha_opcao():
    opcao_escolhida = int(input('Escolha uma opção: '))
    if opcao_escolhida == 1:
        print('Cadastrar restaurante')
    elif opcao_escolhida == 2:
        print('Listar restaurante')
    elif opcao_escolhida == 3:
        print('Ativar restaurante')
    else:
        finalizar_app()

def main():
    exibir_nome_programa()
    exibir_opcoes()
    escolha_opcao()

if __name__ == '__main__':
    main()

# match expressão:
    # case padrão_1:
        # Código a ser executado se expressão corresponder a padrão_1
    # case padrão_2:
        # Código a ser executado se expressão corresponder a padrão_2
    # ... outros casos ...
    # case _:
        # Código a ser executado se nenhum dos padrões anteriores corresponder. Isso é útil para tratar casos não específicos.