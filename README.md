# Salário líquido no Brasil em 2026 — tabela por faixa de salário bruto

Tabela de **salário líquido** para 28 faixas de salário bruto, de R$ 1.500 a R$ 15.000, calculada com as tabelas oficiais de **INSS e IRRF de 2026** (Portaria Interministerial MPS/MF nº 13/2026 e Receita Federal, com o redutor da Lei 15.270/2025). Sem dependentes, pensão, vale-transporte ou plano de saúde; com o desconto simplificado quando mais vantajoso.

**Resposta curta:** com salário bruto de R$ 3.000, o líquido é **R$ 2.751,40** (INSS R$ 248,60, IRRF R$ 0). A partir de R$ 5.000,01 começa a retenção de IRRF. O teto de contribuição do INSS é R$ 988,09.

**Versão em página:** https://jhonnysabino.github.io/salario-liquido-brasil-2026/

| Salário bruto | INSS | IRRF | Salário líquido | Alíquota efetiva |
|---:|---:|---:|---:|---:|
| R$ 1.500,00 | R$ 112,50 | R$ 0,00 | **R$ 1.387,50** | 7,50% |
| R$ 2.000,00 | R$ 155,69 | R$ 0,00 | **R$ 1.844,32** | 7,78% |
| R$ 2.500,00 | R$ 200,69 | R$ 0,00 | **R$ 2.299,32** | 8,03% |
| R$ 3.000,00 | R$ 248,60 | R$ 0,00 | **R$ 2.751,40** | 8,29% |
| R$ 3.500,00 | R$ 308,60 | R$ 0,00 | **R$ 3.191,40** | 8,82% |
| R$ 4.000,00 | R$ 368,60 | R$ 0,00 | **R$ 3.631,40** | 9,21% |
| R$ 4.500,00 | R$ 431,51 | R$ 0,00 | **R$ 4.068,49** | 9,59% |
| R$ 5.000,00 | R$ 501,51 | R$ 0,00 | **R$ 4.498,49** | 10,03% |
| R$ 5.500,00 | R$ 571,51 | R$ 190,47 | **R$ 4.738,02** | 13,85% |
| R$ 6.000,00 | R$ 641,51 | R$ 385,10 | **R$ 4.973,38** | 17,11% |
| R$ 6.500,00 | R$ 711,51 | R$ 569,93 | **R$ 5.218,56** | 19,71% |
| R$ 7.000,00 | R$ 781,51 | R$ 754,75 | **R$ 5.463,74** | 21,95% |
| R$ 7.500,00 | R$ 851,51 | R$ 919,60 | **R$ 5.728,88** | 23,61% |
| R$ 8.000,00 | R$ 921,51 | R$ 1.037,85 | **R$ 6.040,63** | 24,49% |
| R$ 8.500,00 | R$ 988,09 | R$ 1.157,05 | **R$ 6.354,86** | 25,24% |
| R$ 9.000,00 | R$ 988,09 | R$ 1.294,55 | **R$ 6.717,36** | 25,36% |
| R$ 9.500,00 | R$ 988,09 | R$ 1.432,05 | **R$ 7.079,86** | 25,48% |
| R$ 10.000,00 | R$ 988,09 | R$ 1.569,55 | **R$ 7.442,36** | 25,58% |
| R$ 10.500,00 | R$ 988,09 | R$ 1.707,05 | **R$ 7.804,86** | 25,67% |
| R$ 11.000,00 | R$ 988,09 | R$ 1.844,55 | **R$ 8.167,36** | 25,75% |
| R$ 11.500,00 | R$ 988,09 | R$ 1.982,05 | **R$ 8.529,86** | 25,83% |
| R$ 12.000,00 | R$ 988,09 | R$ 2.119,55 | **R$ 8.892,36** | 25,90% |
| R$ 12.500,00 | R$ 988,09 | R$ 2.257,05 | **R$ 9.254,86** | 25,96% |
| R$ 13.000,00 | R$ 988,09 | R$ 2.394,55 | **R$ 9.617,36** | 26,02% |
| R$ 13.500,00 | R$ 988,09 | R$ 2.532,05 | **R$ 9.979,86** | 26,08% |
| R$ 14.000,00 | R$ 988,09 | R$ 2.669,55 | **R$ 10.342,36** | 26,13% |
| R$ 14.500,00 | R$ 988,09 | R$ 2.807,05 | **R$ 10.704,86** | 26,17% |
| R$ 15.000,00 | R$ 988,09 | R$ 2.944,55 | **R$ 11.067,36** | 26,22% |

## O que a tabela mostra

- **Até R$ 5.000,00:** IRRF zero (redutor da Lei 15.270/2025 apaga o imposto).
- **De R$ 5.000,01 a R$ 7.350,00:** IRRF reduzido (redutor decrescente).
- **Acima de R$ 7.350,00:** IRRF integral pela tabela progressiva.
- **INSS:** progressivo por faixa (7,5% a 14%), teto de R$ 988,09.
- **Desconto simplificado:** R$ 607,20 — usado quando mais vantajoso que o INSS.

## Como a conta é feita

Salário líquido = salário bruto − INSS − IRRF. A base do IRRF é o salário bruto menos o INSS ou o desconto simplificado (o que for maior). Depois aplica-se o redutor da Lei 15.270/2025.

Sem dependentes, pensão alimentícia, vale-transporte ou plano de saúde.

## Dados abertos

A tabela está em [`dados/salario-liquido-2026.csv`](dados/salario-liquido-2026.csv).

Você pode usar os dados citando a fonte: **Moedux — Salário líquido no Brasil (2026), https://github.com/jhonnysabino/salario-liquido-brasil-2026**

## Calcule com o seu salário

Calculadora interativa (sem cadastro): https://www.moedux.com/calculadoras/salario-liquido?utm_source=github&utm_medium=repo&utm_campaign=salario-liquido-2026

Prévia do Mar Vermelho (quando o dinheiro acaba): https://www.moedux.com/previa-mar-vermelho?utm_source=github&utm_medium=repo&utm_campaign=salario-liquido-2026
