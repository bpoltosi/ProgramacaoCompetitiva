valor_centavos = int(round(float(input()) * 100))

notas = [10000, 5000, 2000, 1000, 500, 200]
moedas = [100, 50, 25, 10, 5, 1]

print("NOTAS:")
for n in notas:
    qtd = valor_centavos // n
    valor_centavos %= n
    reais = n // 100
    centavos = n % 100
    print(f"{qtd} nota(s) de R$ {reais}.{centavos:02d}")

print("MOEDAS:")
for m in moedas:
    qtd = valor_centavos // m
    valor_centavos %= m
    reais = m // 100
    centavos = m % 100
    print(f"{qtd} moeda(s) de R$ {reais}.{centavos:02d}")