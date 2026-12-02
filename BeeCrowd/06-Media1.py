valorA = float(input())
valorB = float(input())

def calculaMedia (valorA,valorB):
    pesoA = valorA * 3.5
    pesoB = valorB * 7.5

    mediaFinal = (pesoA+pesoB) / 11
    return mediaFinal

print(f"MEDIA = {calculaMedia(valorA,valorB):.5f}")