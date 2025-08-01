usuarios = []

def recebe_opcao(mensagem):
    while True:
        try:
            print('''
--------- MENU ---------
1 | Cadastrar user
2 | Acessar dados user 
3 | Apagar user
4 | Sair
------------------------''')
            opcao = int(input(mensagem))
            if opcao in [ 1, 2, 3, 4]:
                return opcao
            else:
                print('Escolha entre os menus 1, 2, 3 ou 4')
        except ValueError:
            print('utilize apenas números')

def recebe_nome_user(mensagem):
    while True:
        valor = str(input(mensagem)).strip()
        if all(c.isalpha() or c.isspace() for c in valor) and any(c.isalpha() for c in valor):
            return valor
        else:
            print('Por favor só utilize caracteres validos! [sem caracteres especias]')

def recebe_idade_user(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            if valor > 0:
                return valor
            else:
                print('Digite uma idade valida!')
        except ValueError:
            print('Por favor utilize apenas numeros')

def recebe_sexo_user(mensagem):
    while True:
        valor = str(input(mensagem)).strip().upper()
        if valor in [ 'M', 'F', 'MASCULINO', 'FEMININO']:
            return valor
        else:
            print('Utilize apenas o sexo biologico')

def cadastro_user():
    r = 'S'
    while r == 'S':
        print('------------------------')
        nome = recebe_nome_user('NOME: ')
        idade = recebe_idade_user('IDADE: ')
        sexo = recebe_sexo_user('SEXO: ')
        print('------------------------')
        usuarios.append({
        'nome':nome,
        'idade':idade,
        'sexo': sexo
         })
        while True:
            try:
                r = str(input('Cadastrar outro usuario? [ S | N ] ')).strip().upper()
                if r in ['S', 'N']:
                    break
                else:
                    print('Utilize apenas [ S | N ]!')
            except ValueError:
                print('Sem espaços em branco')


def acessar_dados_user(lista_usuarios):
    if not lista_usuarios:
        print('Nenhum usuario cadastrado ainda.')
    else:
        for i, u in enumerate(lista_usuarios, 1):
            print(f'----{i}º Usuário-----')
            print(f'NOME: {u['nome']}')
            print(f'IDADE: {u['idade']}')
            print(f'SEXO: {u['sexo']}')
        input("\nPressione ENTER para voltar ao menu...")

def apagar_user(usuarios):
    while True:
        if not usuarios:
            print('nenhum usuario para apagar')
        for i, u in enumerate(usuarios, 1):
            print(f'{i} - {u["nome"]}')

        try:
            del_user = int(input('qual usuario deseja apagar? '))
            if del_user < 1 or del_user > len(usuarios):
                print('Usuario não existe')
                input("\nPressione ENTER para voltar ao menu...")
                break

            confirma = input(f'Tem certeza que deseja apagar o {usuarios[del_user - 1]['nome']}? [ S | N ) ').strip().upper()
            if confirma == 'S':
                usuarios.pop(del_user - 1)
                print('Usuario apagado com sucesso.')
                input("\nPressione ENTER para voltar ao menu...")
                break
            elif confirma == 'N':
                print('Operação cancelada')
                input("\nPressione ENTER para voltar ao menu...")
                break
            else:
                print('\nUtilize apenas [ S | N ]!\n')
        except ValueError:
            print('digite valores validos')

def menu():
    while True:
        menu_escolhido = recebe_opcao('SELECIONE: ')
        if menu_escolhido == 1:
            cadastro_user()
        elif menu_escolhido == 2:
            acessar_dados_user(usuarios)
        elif menu_escolhido == 3:
            apagar_user(usuarios)
        elif menu_escolhido == 4:
            print('Saindo do sistema...')
            break