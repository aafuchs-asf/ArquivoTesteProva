def cont():
    while True:
    
        try:

            quest = input('Deseja adicionar mais informações?(S/N): ').upper().capitalize()[0]

            if quest == 'S':

                return True
                break
            
            else:

                return False
                break
            
        except IndexError:
            print('Por gentileza, preencha conforme as instruções!')
        

with open ("Teste.txt","a") as arquivo:

    y = True
    while y:
        try:
            nome = input('Aluno: ')
            turno = input('Turno (m/v/n): ').upper().capitalize()[0]

            if turno != 'M' and turno != 'V' and turno != 'N':
        
                print('Favor, preencha conforme as instruções!')

            else:

                arquivo.write(f'{nome}, {turno}\n')
                y = cont()

        except IndexError:
            print('Por gentileza, preencha conforme as instruções!')