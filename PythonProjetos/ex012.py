#Calculo com porcentagem estipulada
p1 = float(input('O preço deste produto é R$'))
desc_porcen= float(input('Qual a porcentagem do desconto? '))
np = p1 - desc_porcen * p1 / 100
print('O novo preço deste produto é: R${:.2f}'.format(np))



#preço do produto com 5% de desconto
preco = float(input("Qual o preço do produto:R$ "))
precodesconto = preco - (preco * 5 / 100)
print("O valor do produto era R$ {} e agora com 5% de desconto fica a R${}".format(preco,precodesconto))