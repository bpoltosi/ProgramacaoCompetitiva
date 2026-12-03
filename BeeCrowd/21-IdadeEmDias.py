idade = int(input())

def calcula_idade(x):
    anos = x // 365
    resto = x % 365

    meses = resto // 30
    dias = resto % 30

    return anos,meses,dias

anos, meses, dias = calcula_idade(idade)

print(f"{anos} ano(s)")
print(f"{meses} mes(es)")
print(f"{dias} dia(s)")