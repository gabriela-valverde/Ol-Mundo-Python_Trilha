A = int(input('Digite um número: '))
print('O numero digitado é: {}'.format(A))
A2 = A * 2
A3 = A * 3
A4 = A ** (1/2)

print( 'O dobro é: {}' .format(A2))
print('O seu triplo é {}: ' .format(A3))
print('o sua raíz quadrada é {}:'.format(A4))

print(' O dobro é >> {},  \no triplo >> {}, \ne a raiz quadrada é >> {:.3f}'.format(A2,A3, A4))

# outra forma de calcular
print(f'O seu triplo é: {A3}')
print(f'A raiz quadrada é {A4}')
print(f'O dobro é {A2}' )


A = int(input('Digite um número: '))
print('O numero digitado é: {}'.format(A))

print('O dobro é >> {},  o triplo >> {}, e a raiz quadrada é >> {}'.format((A*2),(A*3),pow(A,(1/2))))
