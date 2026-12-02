'''
Concessionárias de energia cobram em faixas progressivas: cada intervalo de consumo tem 
um preço diferente, e o valor total é a soma das parcelas consumidas em cada faixa (não é 
simplesmente "encontrou a faixa, multiplicou tudo").  
 
Tabela de tarifas (R$ / kWh): 
 
Faixa  Intervalo (kWh)              Preço por kWh 
1      de 0 até 100 (inclusive)       R$ 0,50 
2      de 101 até 200 (inclusive)     R$ 0,75 
3      acima de 200                   R$ 1,2 
 
Escreva um programa em linguagem Python que:  
 
a) Leia o consumo em kWh do mês (um número inteiro).  
b) Calcule o valor a pagar somando as parcelas de cada faixa atravessada.  
c) Exiba o resultado no formato: Valor a pagar: R$ X.XX 
 
Casos de Teste: 
  
●  Entrada:  80   →  Valor a pagar: R$ 40.00  
●  Entrada: 100   →  Valor a pagar: R$ 50.00  
●  Entrada: 150   →  Valor a pagar: R$ 87.50  
●  Entrada: 200   →  Valor a pagar: R$ 125.00  
●  Entrada: 250   →  Valor a pagar: R$ 185.00  
●  Entrada:   0   →  Valor a pagar: R$ 0.00  
'''

# variáveis
kwh = int(input('Digite quantos kWh foram consumidos: '))


if kwh <= 100:
    preco = kwh * 0.50
    
    print(f'Valor a pagar: R${preco}0')

elif kwh <= 200:
    novokwh = kwh - 100
    
    preco1 = 100 * 0.50
    
    preco2 = novokwh * 0.75
    
    precototal = preco1 + preco2
    
    print(f'Valor a pagar: R${precototal}0')

elif kwh > 200:
    novokwh = kwh - 200
    
    preco1 = 100 * 0.50
    
    preco2 = 100 * 0.75
    
    preco3 = novokwh * 1.2
    
    precototal = preco1 + preco2 + preco3
    
    print(f'Valor a pagar: R${precototal}0')

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    