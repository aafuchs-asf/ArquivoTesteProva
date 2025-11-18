
with open ("Teste.txt", "r") as dados:

    inf = dados.read()
    conteudos = inf.split('\n')
    lista = []

    for conteudo in conteudos:

        listaInicial = conteudo.split(',')
        lista.append(listaInicial)

    for pessoas in lista:

        try:
            if pessoas[1] == ' M':

                with open ("AlunosMatutino.txt","a") as arquivo:
                    arquivo.write(f'{pessoas[0]}\n')

            elif pessoas[1] == ' V':

                with open ("AlunosVerpertino.txt","a") as arquivo:
                    arquivo.write(f'{pessoas[0]}\n')

            elif pessoas[1] == ' N':

                with open ("AlunosNoturno.txt","a") as arquivo:
                    arquivo.write(f'{pessoas[0]}\n')
        except Exception :
            print('')