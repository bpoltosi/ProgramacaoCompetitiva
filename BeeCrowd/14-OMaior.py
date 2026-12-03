a, b, c = map(int, input().split())

def calcula_maior(x, y):
    return (x + y + abs(x - y)) // 2

maior_ab = calcula_maior(a, b)
maior_abc = calcula_maior(maior_ab, c)
print(f"{maior_abc} eh o maior")