lista_nome = []
lista_idades = []

def adicionar_valor():
    escolha_adicionar = input("Escolha, quer adicionar nome(1) ou idade(2)?")
    
    # Adicionar Nome
    if escolha_adicionar == "1":
        nome_adicionado = input("Qual o nome? ").lower()
        lista_nome.append(nome_adicionado)
        
    # Adicionar Idade
    elif escolha_adicionar == "2":
        idade_adicionada = int(input("Qual a idade? "))
        lista_idades.append(idade_adicionada)
    else:
        print("Opção INVÁLIDA!")
        

def remover_valor():
    # Remover o que? Nome ou idade!
    escolha_remover = input("Quer remover qual item: nome(1) idade(2) ? ")
    # Remover como? Conteúdo ou ÍNDICE?
    como_remover = input("Remover por: Conteúdo(1) ou Índice (2)")

    # Escolher remover NOME
    if escolha_remover == "1":
        escolha = lista_nome
    # Escolher remover IDADE
    elif escolha_remover == "2":
        escolha = lista_idades
    else:
        print("Opção inválida!")
        return
    
    # REMOVENDO PELO CONTEÚDO
    if como_remover == "1":
        # Pegar valor pelo CONTÉUDO
        valor_remover = input("Digite o contéudo que quer remover: ")
        # Verificando se existe no array ANTES de remover
        if valor_remover in escolha:
            escolha.remove(valor_remover)
        else:
            print("Você digitou um valor que NÃO EXISTE!")
        
    # REMOVENDO PELO ÍNDICE
    elif como_remover == "2":
        # Pegar valor pelo ÍNDICE
        valor_remover = int(input("Digite o valor(conteúdo) do índice para remoção: "))
        
        if valor_remover < len(escolha):
            escolha.pop(valor_remover)
        else:
            print("Não existe o ÍNDICE para remoção")

    
def visualizar_valor():
    print(f"Lista de Nomes: {lista_nome}")
    print(f"Lista de Idades: {lista_idades} ")
    
    # Quer buscar algo específico?
    buscar_item = input("Quer buscar algo em específico: Sim(1) ou Não(2)")
    
    # Fazer a busca pelo nome ou pela idade?
    if buscar_item == "1":
        qual_lista = input("Você quer ver nome(1) ou idade(2)? ")
        
        # Escolher visualizar algo da lista NOME
        if qual_lista == "1":
            escolha = lista_nome
        elif qual_lista == "2":
            escolha = lista_idades
        else:
            print("Lista inexistente!")
        
        # Escolher entre CONTEÚDO E ÍNDICE
        conteudo_ou_indice = input("Quer ver pelo conteudo(1) ou pelo indice(2)? ")
        
        # Buscando PELO CONTEÚDO
        if conteudo_ou_indice == "1":
            conteudo = input("Digite o conteúdo para VISUALIZAR (ou confirmar a existência!)")
            
            if conteudo in escolha:
                print(f"O valor atrelado a esse conteúdo é: {conteudo}, ele EXISTE!")
            else:
                print(f"Valor não corresponde com nenhum da LISTA!")
        
        # Buscando PELO ÍNDICE
        if conteudo_ou_indice == "2":
            conteudo = int(input("Digite o valor do índice para VISUALIZAR (ou confirmar a existência)"))    
            
            if conteudo < len(escolha):
                print(f"O valor {conteudo} corresponde ao índice que EXISTE na lista!")
            else:
                print("Esse valor não corresponde a nenhum índice na LISTA")


execucao_programa = True

while execucao_programa:
    
    print("""////// MENU PRINCIPAL ///////
          1 - Adicionar
          2 - Remover
          3 - Visualizar/Buscar
          4 - Sair
          """)
    
    opcao_menu = int(input("Digite uma opção das disponíveis acima: "))  
    if opcao_menu == 1:
        adicionar_valor()
    elif opcao_menu == 2:
        remover_valor()
    elif opcao_menu == 3:
        visualizar_valor()
    elif opcao_menu == 4:
        print("Você decidiu encerrar o programa!")
        execucao_programa = False
    else:
        print("Opção inválida, digite uma das 4 disponíveis!")