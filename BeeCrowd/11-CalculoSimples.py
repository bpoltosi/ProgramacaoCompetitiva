def calculaValor(numeroPecas, valorUnitarioPecas):
    valor = numeroPecas * valorUnitarioPecas
    return valor

dados1 = input().split()
codigoPeca1 = int(dados1[0])
numeroPecas1 = int(dados1[1])
valorUnitarioPecas1 = float(dados1[2])

dados2 = input().split()
codigoPeca2 = int(dados2[0])
numeroPecas2 = int(dados2[1])
valorUnitarioPecas2 = float(dados2[2])

valorTotal = calculaValor(numeroPecas1, valorUnitarioPecas1) + calculaValor(numeroPecas2, valorUnitarioPecas2)

print(f"VALOR A PAGAR: R$ {valorTotal:.2f}")
