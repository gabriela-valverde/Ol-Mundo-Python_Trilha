#Crie um programa que leia um numero rel qualquer pleo teclado e mostra na tela a sua posiç]ao Inteira
# import math
#num = float(input("Digite um número: "))
#print( "O valor digitado é, {} e sua porção inteira é, {}" .format(num,math.trunc(num)))

#porção inteira com função int
#num = float(input("Digite aqui um valor qualquer:  "))
#print("O valor digiotado é:  {}, e o valor inteiro é: {}" .format(num, int(num)))

from math import trunc
num = float(input("Digite aqui um valor qualquer:  "))
print("O valor digitado é:  {}, e o valor inteiro é: {}" .format(num, trunc(num)))




