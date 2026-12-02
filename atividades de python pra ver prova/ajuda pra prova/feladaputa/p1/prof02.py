# solucao para a questao 2

consumo = int(input("Informe o consumo em kWh: "))

valor = 0.0

if consumo <= 100 :
    valor = consumo * 0.50
elif consumo <= 200 :
    valor = (100 * 0.50) + (consumo - 100) * 0.75
else :
    valor = (100 * 0.50) + (100 * 0.75) + (consumo - 200) * 1.20

print(f"Valor a pagar: R$ {valor:.2f}")