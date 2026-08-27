lista_alunos = []


while True:
    lista_funcoes = int(input('Digite o que gostaria de executar: 1 - Adicionar aluno | 2 - Listar todos os alunos | 3- Buscar pelo nome | 4 - Remover Aluno | 5 - Mostrar media geral das notas | 6 - sair: '))         
    if lista_funcoes == 1:
        
        while True:
            nome = input('Digite o nome do aluno: ')
            idade = int(input('Digite a idade do aluno: '))
    
            while True:  
                 nota = float(input('digite a nota do aluno: '))
                

                 if nota < 0 or nota > 10:
                    
                    print(f'Não foi possivel adicionar ')
                    continue
                 break
            aluno = {
                        'nome': nome,
                        'idade': idade,
                        'nota': nota
                        }
            
            lista_alunos.append(aluno)
            continuar = input('Deseja continuar? [s/n]')
            if continuar.lower() == 'n':     
                  break
        
                
    elif lista_funcoes == 2:
        if len(lista_alunos) == 0:
            print('Não existem usuários cadastrados nessa lista ')
        else:
            for aluno in lista_alunos:
                if len(lista_alunos) != 0:
                    print(f'Nome: {aluno['nome']}'),
                    print(f'Idade: {aluno['idade']}'),
                    print(f'Nota: {aluno['nota']}')
                               
    elif lista_funcoes == 3:
        buscar_aulno = input('digite o nome do aluno: ')
        encontrado = False
        for aluno in lista_alunos:
            if aluno['nome'].lower() == buscar_aulno.lower():
                encontrado = True
                print(f'foram encontrados os dados do aluno:  {aluno['idade']} ')
                print(f'{aluno['nota']}')
                break
        if encontrado ==False:
             print('Aluno não encontrado')
            
        
    elif lista_funcoes == 4:
        remover_aluno = input('digite o nome do aluno: ')
        encontrou = False

        for aluno in lista_alunos:
          if aluno['nome'].lower() == remover_aluno.lower():  
            encontrou = True
            resp_remove = input(f'deseja remover {remover_aluno}? [sim/nao]')

            if resp_remove.lower() == "sim":
             lista_alunos.remove(aluno)
             print(f'usuário removido')
            else:
                break
        if encontrou == False:
         print(f'Aluno {remover_aluno} não foi localizado para remoção')

    elif lista_funcoes == 5:
        
        # sum soma das nota armazenada em n1
        # len = quantidade de notas adicionadas
        if not lista_alunos: 
            print('Não ha notas a serem calculadas')
            continue
        notas_aluno=[]       
        for aluno in lista_alunos:
            notas_aluno.append(aluno['nota'])
        

        realizar_med = input('Deseja realizar o calculo das medias? [s/n]')
        
        if realizar_med.lower() == 's':
         qaluno = len(lista_alunos)
         soma_notas = sum(notas_aluno)           
         media_geral =  soma_notas / qaluno  
         print(f'A média geral das notas dos alunos é {media_geral}') 
           
        
    if lista_funcoes == 6:
     while True:  
        print('Saindo do programa :)')
        break
