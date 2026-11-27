# Demonstracao por inducao matematica
# 1*2*3 + 2*3*4 + ... + n*(n+1)*(n+2) = n*(n+1)*(n+2)*(n+3)/4, para n >= 1

import random

def somar_produtos(n):
    # Soma os produtos dos tres numeros consecutivos, de 1 ate n.
    soma = 0

    for numero in range(1, n + 1):
        soma = soma + numero * (numero + 1) * (numero + 2)

    return soma


def usar_formula(n):
    # Calcula o lado direito da identidade.
    return n * (n + 1) * (n + 2) * (n + 3) // 4


def mostrar_prova(k):
    print("DEMONSTRACAO POR INDUCAO MATEMATICA")
    # foram usadas ───────────\n       4\n para as divisões ficarem mais claro no terminal, a formula comentada paras facilitar a leitura no codigo.

    #print("1*2*3 + 2*3*4 + ... + n*(n+1)*(n+2) = (n*(n+1)*(n+2)*(n+3))/4, para n >= 1")
    print("1*2*3 + 2*3*4 + ... + n*(n+1)*(n+2) = n*(n+1)*(n+2)*(n+3)  para n >= 1\n                                      ───────────────────\n                                                4\n")

    # BASE: verificamos que a igualdade vale para n = 1.
    print("1. BASE (n = 1)")
    #print("Lado esquerdo: 1*2*3 =", somar_produtos(1))
    print("Lado esquerdo: 1*2*3 =", somar_produtos(1))

    #print("Lado direito: (1*2*3*4)/4 =", usar_formula(1))
    print("Lado direito: 1*2*3*4 =", usar_formula(1),"\n              ───────\n                 4\n")
    print("A base e verdadeira.\n")

    # HIPOTESE: supomos que a igualdade vale para n = k.
    print("2. HIPOTESE (n = k)")
    print("Supomos que:")
    #print("1*2*3 + 2*3*4 + ... + k*(k+1)*(k+2) = (k*(k+1)*(k+2)*(k+3))/4\n")
    print("1*2*3 + 2*3*4 + ... + k*(k+1)*(k+2) = k*(k+1)*(k+2)*(k+3)\n                                      ───────────────────\n                                               4\n")

    # TESE: usando a hipotese, provamos o caso seguinte, n = k + 1.
    print("3. TESE (n = k + 1)")
    #print("1*2*3 + 2*3*4 + ... + k*(k+1)*(k+2) + (k+1)*(k+2)*(k+3) = (k+1)*((k+1)+1)*((k+1)+2)*((k+1)+3)/4\n")
    print("1*2*3 + 2*3*4 + ... + k*(k+1)*(k+2) + (k+1)*(k+2)*(k+3) = (k+1)*(k+2)*(k+3)*(k+4)\n                                                           ─────────────────────\n                                                                      4\n")
    
    #print("= (k*(k+1)*(k+2)*(k+3))/4 + (k+1)*(k+2)*(k+3)")
    print("= k*(k+1)*(k+2)*(k+3)\n  ────────────────── + (k+1)*(k+2)*(k+3)\n          4\n")
    
    # Esse eu não deixar no mesmo padrão que as outras divisões.
    print("= (k+1)*(k+2)*(k+3)*(k/4 + 1)\n")
    
    #print("= (k+1)*(k+2)*(k+3)*(k+4)/4")
    print("= (k+1)*(k+2)*(k+3)*(k+4)\n   ────────────────────\n             4\n")
    
    #print("= (k+1)*((k+1)+1)*((k+1)+2)*((k+1)+3)/4\n")
    print("=  (k+1)(k+2)(k+3)(k+4)\n   ────────────────────\n             4\n")

    # Conferimos numericamente o caso k + 1 para mostrar um exemplo.
    print("EXEMPLO NUMERICO: k =", k)
    print("Lado esquerdo para n = k + 1:", somar_produtos(k + 1))
    print("Lado direito para n = k + 1:", usar_formula(k + 1))

    if somar_produtos(k + 1) == usar_formula(k + 1):
        print("Os resultados sao iguais.")
        print("\n\u2234 Pelo P.I.M., P(n) é verdadeira \u2200n \u2208 \u2115*.\n")
    else:
        print("Os resultados NÃO são iguais.")
        print("a tese não foi verificada para n = k + 1.\n")


mostrar_prova(random.randint(2, 25))