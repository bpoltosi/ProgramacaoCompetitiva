def calculaVolume (raio):
    pi = 3.14159
    volume = (4/3) * pi * (raio**3)
    return volume

raio = float(input())
print(f"VOLUME = {calculaVolume(raio):.3f}")