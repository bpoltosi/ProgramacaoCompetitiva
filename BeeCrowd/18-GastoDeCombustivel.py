mediaConsumo = 12 #12km/l
tempoGasto = int(input()) #horas
velocidadeMedia = int(input()) #km/h

def calcula_combustivel(x,y):
    distancia = x * y
    return (distancia / mediaConsumo)

print(f"{calcula_combustivel(tempoGasto,velocidadeMedia):.3f}")