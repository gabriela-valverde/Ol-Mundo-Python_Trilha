#Mostre o novo salário de 15% do funcionário
salario1 = float(input('O salario do funcionario é: '))
novosalario = salario1 + (salario1 * 15 / 100)
print("O funcionario recebia R${} de salario e agora passará a receber um aumento de 15%. O salário corrigido será de R${:.2f}.".format(salario1, novosalario))

#Porcentagem de salário estipiulada no ato
salario =float(input("Qual o salário atual no funcionário?R$  "))
porcentagemestipulada = float(input("Qual a porcentagem estipulada pela empresa?R$  "))
novosalario = salario + (salario * porcentagemestipulada / 100)
print("O Salário anterior era de R$ {:.2f} e agora o novo salário do funcionario estipulado de acordo com  novo aumento será de R$ {:.2f} .".format(salario, novosalario))