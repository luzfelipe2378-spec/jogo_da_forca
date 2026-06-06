# Jogo da Forca, linguagens de programação

import random

palavras = ['java', 'python', 'csharp']
chances = 6
ganhou = False 
letras_usuario = [] 
palavra_secreta = random.choice(palavras)

input('Digite "enter" para começar: ')
while True:
    print(f'Você tem {chances} chances.')
   
    for letra in palavra_secreta:
        if letra.lower() in letras_usuario:
            print(letra, end=' ')
        else:
            print('_', end=' ')
    print(' ')
    tentativa = input('Digite uma letra: ')
    letras_usuario.append(tentativa.lower())
    if tentativa.lower() not in palavra_secreta.lower():
        chances -= 1

    if tentativa in palavra_secreta:
        if all(char in letras_usuario for char in palavra_secreta):
            ganhou = True
            print(f'\nParabéns! Você ganhou! A palavra era {palavra_secreta}.')
            break
    if chances == 0:
        print('\nVocê perdeu! A palavra era:', palavra_secreta)
        break