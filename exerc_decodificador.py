while True:
    frase = input('Digite sua frase: ')

    if frase.lower() == 'sair':
        print('Programa encerrado.')
        break

    selecao = input('Você deseja codificar (C) ou decodificar (D) uma frase? ')
    if selecao.lower() == 'c':

        frase_codificada = ''

        for letra in frase:
            if letra == 'a':
                frase_codificada += '@'
            elif letra == 'e':
                frase_codificada += '3'
            elif letra == 'i':
                frase_codificada += '1'
            elif letra == 'o':
                frase_codificada += '0'
            elif letra == 's':
                frase_codificada += '$'
            else:
                frase_codificada += letra
        frase_invertida_codificada = frase_codificada[::-1]
        print()
        print(f'Frase codificada: {frase_codificada}')
        print()
        print(f'Frase codificada invertida: {frase_invertida_codificada}')
        print()

    elif selecao.lower() == 'd':
        frase_decodificada = ''

        for codigo in frase:
            if codigo == '@':
                frase_decodificada += 'a'
            elif codigo == '3':
                frase_decodificada += 'e'
            elif codigo == '1':
                frase_decodificada += 'i'
            elif codigo == '0':
                frase_decodificada += 'o'
            elif codigo == '$':
                frase_decodificada += 's'
            else:
                frase_decodificada += codigo

        frase_invertida_decodificada = frase_decodificada[::-1]
        print()
        print(f'Frase decodificada: {frase_decodificada}')
        print()
        print(f'Frase decodificada invertida: {frase_invertida_decodificada}')
        print()

    else:
        print('Selecione uma opção válida')
    break