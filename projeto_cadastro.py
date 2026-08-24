lista_alunos = []
notas_aluno = []
while True:
    lista_funcoes = int(input('Digite o que gostaria de executar: 1 - Adicionar aluno | 2 - Listar todos os alunos | 3- Buscar pelo nome | 4 - Remover Aluno | 5 - Mostrar media geral das notas | 6 - sair: '))

    
  

    if lista_funcoes == 1:
        while True:
            lista_alunos.append(input('Digite o nome do aluno: '))
            n_1 = float(input('Digite a primeira nota dele:'))
            # n_2 = input('digite a segunda nota dele: ')
            notas_aluno.append(n_1)
            continuar = input('Deseja continuar? [s/n]')
            if continuar.lower() == 'n':
                break
        
                
    elif lista_funcoes == 2:
        print(lista_alunos)
    elif lista_funcoes == 3:
        buscar_auno = input('digite o nome do aluno: ')
        print(lista_alunos.index(buscar_auno))
    elif lista_funcoes == 4:
        remover_aluno = input('digite o nome do aluno: ')
        lista_alunos.remove(remover_aluno)
        print(f'usuário removido aqui esta como a lista ficou: \n {lista_alunos}')
    elif lista_funcoes == 5:
        # sum soma das nota armazenada em n1
        # len = quantidade de notas adicionadas
        qnotas = len(notas_aluno)
        saluno = sum(notas_aluno)
        if qnotas == 0:
             print('Não ha notas a serem calculadas ')
             continue   
        somar_sn = input('Desejar realizar a media das notas? [s/n]')
        if somar_sn.lower() == 's':
         media_geral =  saluno / qnotas  
         print(media_geral)
if lista_funcoes == 6:
 print('Saindo do programa :)')

