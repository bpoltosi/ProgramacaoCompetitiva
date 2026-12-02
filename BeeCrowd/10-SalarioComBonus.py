nomeVendedor = str(input())
salarioFixo = float(input())
valorTotalVendasEfetuadas = float(input())

def calculaSalario(salarioFixo,valorTotalVendasEfetuadas):
    salario = salarioFixo + (valorTotalVendasEfetuadas * 0.15)
    return salario

print(f"TOTAL = R$ {calculaSalario(salarioFixo,valorTotalVendasEfetuadas):.2f}")