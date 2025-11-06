# faça um programa que leia algo pelo teclado o seu tipo
# primitivo e todas as informações possiveis sobre ele.

B = input('Digite algo: ')
print('O tipo primitivo é: ', type(B))
print('So tem espaços?: ', B.isspace())
print('É somente um numero?: ', B.isnumeric())
print('está em miniscusla?: ', B.islower())
print('está capitalizada?: ', B.istitle())
print('É alphanumerico?:', B.isalpha())
print('è uam indentificação', B.isidentifier())
print('.............',B.isupper() )
print('............', B.isalnum())


