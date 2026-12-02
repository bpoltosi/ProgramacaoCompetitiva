A = float(input())
B = float(input())
C = float(input())


def calculaMedia(A,B,C):
    pesoA = A * 2
    pesoB = B * 3
    pesoC = C * 5

    mediaFinal = (pesoA+pesoB+pesoC)/10

    return mediaFinal

print(f"MEDIA = {calculaMedia(A,B,C):.1f}")