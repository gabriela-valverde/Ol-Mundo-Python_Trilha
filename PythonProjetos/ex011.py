


#fazer um programa que leia a largura e a altura  de uma
#parede em metros, calcule a sua [area e a quatidade de tinta necess[aria
#para pinta-la, sabendo que cada litro de tinta, pinta uma área de 2m²

hparede = float(input("Digite a altura da parede:  "))
lparede = float(input("Digite a largura da parede:  "))
areaparede = lparede * hparede
tintas = areaparede / 2
print("A área total é {}, então serão necessarios {} litros de tinta " .format(areaparede,tintas ))


