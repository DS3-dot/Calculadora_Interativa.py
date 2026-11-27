while True :

    n1 = int(input( ' Digite o primeiro valor: ' ))
    n2 = int(input( ' Digite o segundo valor: ' ))
    op = str(input( ' Digite a operação matemática (+, -, * e /) : ' ))

    if op  ==  '+' :
       print ( f'{n1 + n2:.2f}' )

    elif op  ==  '-' :
       print ( f'{n1 - n2:.2f}' )

    elif op  ==  '*' :
       print ( f'{n1 * n2:.2f}' )

    elif op  ==  '/' and n2 != 0 :
       print(f'{n1 / n2:.2f}')

    else:
           print ('Não é possivel dividir um numero por zero!')

    sair = input('Digite SAIR para encerrar ou CONTINUAR para prosseguir:').upper()

    if sair == 'SAIR':
        print ('Programa encerrado!')

        break














