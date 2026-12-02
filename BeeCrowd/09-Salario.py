numeroFuncionario = int(input())
horasTrabalhadas = int(input())
valorHora = float(input())

def calculaSalario(horasTrabalhadas,valorHora):
    salario = horasTrabalhadas * valorHora
    return salario

print(f"NUMBER = {numeroFuncionario}")
print(f"SALARY = U$ {calculaSalario(horasTrabalhadas,valorHora):.2f}")