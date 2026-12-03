def calculaAreaTriangulo(base,altura):
    areaTriangulo = (base * altura) / 2
    return areaTriangulo

def calculaAreaCirculo(raio):
    pi = 3.14159
    areaCirculo = pi * (raio**2)
    return areaCirculo

def calculaAreaTrapezio(base1,base2,altura):
    areaTrapezio = (base1+base2)*altura/2
    return areaTrapezio

def calculaAreaQuadrado(lado):
    areaQuadrado = lado**2
    return areaQuadrado

def calculaAreaRetangulo(lado1,lado2):
    areaRetangulo = lado1 * lado2
    return areaRetangulo

dados1 = input().split()
A = float(dados1[0])
B = float(dados1[1])
C = float(dados1[2])

print(f"TRIANGULO: {calculaAreaTriangulo(A,C):.3f}")
print(f"CIRCULO: {calculaAreaCirculo(C):.3f}")
print(f"TRAPEZIO: {calculaAreaTrapezio(A,B,C):.3f}")
print(f"QUADRADO: {calculaAreaQuadrado(B):.3f}")
print(f"RETANGULO: {calculaAreaRetangulo(A,B):.3f}")