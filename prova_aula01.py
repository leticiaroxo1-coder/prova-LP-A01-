#Desafio:
#A empresa de um cliente do advogado quer saber se o trabalhador tem direito à multa de 40% sobre o saldo do FGTS. Caso o trabalhador tenha trabalhado por mais de 1 ano na empresa, a multa será de 40% sobre o valor do FGTS. Caso contrário, não haverá multa.

#O código deve receber o tempo de serviço do trabalhador e o valor do FGTS, e devolver o valor da multa a ser paga.

#Se o tempo de serviço for superior a 1 ano, aplicar 40% sobre o saldo do FGTS.

#Caso contrário, retornar que não há multa.

tempo = float(input('Digite o tempo de serviço em anos: '))
fgts = float(input('Digite o valor do fgts: '))

if tempo > 1:
    multa = fgts * 0.40
    print(f"A multa será de: R$ {multa:.2f}")
else:
    print("Não há multa rescisória, pois o tempo de serviço é inferior a 1 ano. ")    
    

