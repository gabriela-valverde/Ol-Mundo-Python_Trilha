#faça um programa que leia na tela o comprimento
#do cateto oposto e dp cateto
#adjacente de um triângulo retângulo,
#calcule e mostra o comprimento da

#catetoposto = float(input("Digite aqui o cateto oposto: "))
#catetoajacente = float(input("Digite aqui o cateto adjacente:  "))
#hipotenusa = (catetoposto ** 2 + catetoajacente ** 2) ** (1/2)
#print("O Valor da hipotenusa é: {:.2f}".format(hipotenusa))

#Calculo da hipotenusa: é necessáriuo importar para acharmos o calculo
# da hipotenusa.

from math import hypot
catetoposto = float(input("Digite aqui o cateto oposto: "))
catetoajacente = float(input("Digite aqui o cateto adjacente:  "))
hipotenusa = hypot(catetoposto, catetoajacente)
print("O valor da hipotenusa é: {:.2f}" .format(hipotenusa))