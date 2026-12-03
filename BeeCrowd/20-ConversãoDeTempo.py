N = int(input())

def calcula_horas(x):
    horas = x // 3600
    resto = x % 3600

    minutos = resto // 60
    resto = resto % 60

    segundos = resto

    return horas,minutos,segundos

horas, minutos, segundos = calcula_horas(N)

print(f"{horas}:{minutos}:{segundos}")