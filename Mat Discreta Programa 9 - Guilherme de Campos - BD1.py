# Demonstração por indução.
# 1³ + 3³ + ... + (2n - 1)³ = n²(2n² - 1)

import random


def somar_cubos_impares(n):
    # Soma os n primeiros cubos ímpares.
    soma = 0

    # O primeiro número ímpar é 1. A cada volta, usamos o próximo ímpar.
    for numero in range(1, 2 * n, 2):
        soma = soma + numero ** 3

    return soma


def usar_formula(n):
    # Calcula o lado direito da igualdade.
    return n ** 2 * (2 * n ** 2 - 1)


def mostrar_prova(k):
    # Mostra a base, a hipótese e a tese da indução.
    print("PROVA POR INDUÇÃO MATEMÁTICA")
    print("1³ + 3³ + 5³ + ... + (2n - 1)³ = n²(2n² - 1)\n")

    # BASE: verificamos se a fórmula funciona para n = 1.
    print("1. BASE (n = 1)")
    print("Lado esquerdo: 1³ =", somar_cubos_impares(1))
    print("Lado direito: 1²(2 · 1² - 1) =", usar_formula(1))
    print("A base é verdadeira.\n")

    # HIPÓTESE: supomos que a fórmula funciona para n = k.
    print("2. HIPÓTESE DE INDUÇÃO (n = k)")
    print("1³ + 3³ + ... + (2k − 1)³ = k²(2k² − 1)\n")

    # TESE: queremos provar que também funciona para n = k + 1.
    print("3. TESE (n = k + 1)")
    print("1³ + 3³ + ... + (2k − 1)³ + (2k + 1)³ = (k + 1)²(2(k + 1)² − 1)")
    print("k²(2k² − 1) + (2k + 1)³")
    print("= 2k⁴ + 8k³ + 11k² + 6k + 1")
    print("= (k + 1)²(2k² + 4k + 1)")
    print("= (k + 1)²(2(k + 1)² - 1)\n")

    # Conferimos um exemplo com um valor escolhido de k.
    print("EXEMPLO NUMÉRICO: k =", k)
    print("Lado esquerdo para n = k + 1:", somar_cubos_impares(k + 1))
    print("Lado direito para n = k + 1:", usar_formula(k + 1))
    if somar_cubos_impares(k + 1) == usar_formula(k + 1):
        print("Os resultados são iguais.")
        print("\n\u2234 Pelo P.I.M., P(n) é verdadeira \u2200n \u2208 \u2115*.\n")
    else:
        print("Os resultados NÃO são iguais.")
        print("a tese não foi verificada para n = k + 1.\n")


mostrar_prova(random.randint(2, 25))