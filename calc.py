# Replicates internal/features/pseo/tax_tables.go (2026 tables)
inss_faixas = [(1621.00, 0.075), (2902.84, 0.09), (4354.27, 0.12), (8475.55, 0.14)]
inss_teto = 988.09
desconto_simplificado = 607.20
irrf_faixas = [(2428.80, 0, 0, False), (2826.65, 0.075, 182.16, False), (3751.05, 0.15, 394.16, False), (4664.68, 0.225, 675.49, False), (0, 0.275, 908.73, True)]
reducao_isencao = 5000.00
reducao_integral = 7350.00
reducao_teto = 312.89
reducao_coef = 0.133145
reducao_const = 978.62

def calc_inss(salario):
    total = 0.0
    anterior = 0.0
    for ate, aliq in inss_faixas:
        if salario <= anterior:
            break
        base = min(salario, ate)
        total += (base - anterior) * aliq
        anterior = ate
    return min(total, inss_teto)

def irrf_tabela(base):
    for ate, aliq, ded, acima in irrf_faixas:
        if not acima and base > ate:
            continue
        if aliq == 0:
            return 0.0
        return base * aliq - ded
    return 0.0

def reducao_irrf(rendimento):
    if rendimento <= reducao_isencao:
        return reducao_teto
    if rendimento <= reducao_integral:
        return max(0.0, reducao_const - reducao_coef * rendimento)
    return 0.0

def calc_irrf(base, rendimento_bruto):
    if base <= 0:
        return 0.0
    imposto = irrf_tabela(base)
    if imposto <= 0:
        return 0.0
    reducao = min(imposto, reducao_irrf(rendimento_bruto))
    return max(0.0, imposto - reducao)

def salario_liquido(salario):
    inss = calc_inss(salario)
    desconto = max(inss, desconto_simplificado)  # deducoes=0
    base = salario - desconto
    if base < 0:
        base = 0
    irrf = calc_irrf(base, salario)
    return salario - inss - irrf, inss, irrf

rows = []
for v in range(1500, 15500, 500):
    liq, inss, irrf = salario_liquido(v)
    rows.append((v, inss, irrf, liq))
    print(f"{v}\t{inss:.2f}\t{irrf:.2f}\t{liq:.2f}")

import csv
with open("dados.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["salario_bruto", "inss", "irrf", "salario_liquido", "aliquota_efetiva"])
    for v, inss, irrf, liq in rows:
        w.writerow([f"{v:.2f}", f"{inss:.2f}", f"{irrf:.2f}", f"{liq:.2f}", f"{(v-liq)/v*100:.2f}"])
