casos = int(input())

def mdc(a,b):

    a = abs(a)
    b = abs(b)

    while b != 0:
        a, b = b, a % b

    return a


for _ in range(casos):
    partes = input().split()
    n1 = int(partes[0])
    d1 = int(partes[2])
    op = partes[3]
    n2 = int(partes[4])
    d2 = int(partes[6])

    if op == "+":
        num = n1 * d2 + n2 * d1
        den = d1 * d2

    elif op == "-":
        num = n1 * d2 - n2 * d1
        den = d1 * d2

    elif op == "*":
        num = n1 * n2
        den = d1 * d2
        
    else:  # op == "/"
        num = n1 * d2
        den = n2 * d1

    divisor = mdc(num, den)
    num_simp = num // divisor
    den_simp = den // divisor

    if den_simp < 0:
        num_simp = -num_simp
        den_simp = -den_simp

    print(f"{num}/{den} = {num_simp}/{den_simp}")