distanciaTotal = int(input())
combustivelTotalGasto = float(input())

def calcula_consumo(x,y):
    return (x/y)

consumo = calcula_consumo(distanciaTotal,combustivelTotalGasto)
print(f"{consumo:.3f} km/l")