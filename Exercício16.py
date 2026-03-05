# Declaração de variáveis
Qhoras = int
Vhora = int
Pdesconto = int
Ndependentes = int
salario = float
salarioL = float
salarioF = float

# Início
Qhoras = int(input("Digite a quantidade de horas trabalhadas:"))
Vhora = int(input("Digite o valor por hora:"))
Pdesconto = int(input("Digite a porcentagem de desconto:"))
Ndependentes = int(input("Digite o número de dependentes:"))
salario = Qhoras * Vhora
Pdesconto = (Pdesconto / 100) * salario
salarioL = salario - Pdesconto
salarioF = salarioL + (Ndependentes * 100)
print ("O salário que você receberá é:", salarioF)

#Fim