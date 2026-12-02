n = 3.14159
raio = float(input())

def calcula_area(raio):
    area = n * (raio ** 2)
    return area

print(f"A={calcula_area(raio):.4f}")