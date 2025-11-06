#015: Escreva um programa que pergunte a quantidade de Km percorridos por
# um carro alugado e a quantidade de dias pelos quais ele foi
# alugado. Calcule o preço a pagar, sabendo que o
# carro custa R$60 por dia e R$0,15 por Km rodado.

dias = float(input("Digite os dias de aluguel:  "))
km = float(input("quantos km rodados? "))
pago = ((dias * 60)+(0.15 * km))
print("O total a pagar será R$ {:.2f}".format(pago))