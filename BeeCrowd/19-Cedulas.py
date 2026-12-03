valor = int(input())

def calcula_cedulas(quantia):
    notas_100 = quantia // 100
    resto = quantia % 100

    notas_50 = resto // 50
    resto = resto % 50

    notas_20 = resto // 20
    resto = resto % 20

    notas_10 = resto // 10
    resto = resto % 10

    notas_5 = resto // 5
    resto = resto % 5

    notas_2 = resto // 2
    moedas_1 = resto % 2

    return notas_100, notas_50, notas_20, notas_10, notas_5, notas_2, moedas_1

n100, n50, n20, n10, n5, n2, n1 = calcula_cedulas(valor)

print(valor)
print(f"{n100} nota(s) de R$ 100,00")
print(f"{n50} nota(s) de R$ 50,00")
print(f"{n20} nota(s) de R$ 20,00")
print(f"{n10} nota(s) de R$ 10,00")
print(f"{n5} nota(s) de R$ 5,00")
print(f"{n2} nota(s) de R$ 2,00")
print(f"{n1} nota(s) de R$ 1,00")