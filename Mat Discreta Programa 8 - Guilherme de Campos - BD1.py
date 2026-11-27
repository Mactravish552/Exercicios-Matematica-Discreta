# Programa 8 - Fecho Transitivo

# Fecho transitivo (definição indutiva da aula):
# 1) todo par de R está no fecho;
# 2) se <a;b> e <b;c> estão no fecho, então <a;c> também está.

# O laço repete a regra 2 até não surgirem pares novos.
def fecho_transitivo(relacao):
    fecho = set(relacao)
    mudou = True
    while mudou:
        novos = {(a, d)
                 for (a, b) in fecho
                 for (c, d) in fecho
                 if b == c and (a, d) not in fecho}
        mudou = len(novos) > 0
        fecho |= novos
    return fecho


# Imprime a relação como matriz de 0 e 1 (linha = origem, coluna = destino).
def imprimir_matriz(conjunto, relacao):
    elementos = sorted(conjunto)
    print("    " + " ".join(f"{e:>2}" for e in elementos))
    print("---+" + "---" * len(elementos))
    for x in elementos:
        linha = ["1" if (x, y) in relacao else "0" for y in elementos]
        print(f"{x:>2} | " + "  ".join(linha))


# Mostra os pares ordenados e a matriz de uma relação.
def mostrar(titulo, conjunto, relacao):
    print(f"\n{titulo}")
    print("Pares: " + ", ".join(f"<{a};{b}>" for (a, b) in sorted(relacao)))
    imprimir_matriz(conjunto, relacao)


# Verifica se a relação é reflexiva: todo <x;x> está em R.
def eh_reflexiva(conjunto, relacao):
    return all((x, x) in relacao for x in conjunto)


# Verifica se a relação é simétrica: se <a;b> está em R, <b;a> também está.
def eh_simetrica(relacao):
    return all((b, a) in relacao for (a, b) in relacao)


# Verifica se a relação é transitiva: se <a;b> e <b;c> estão em R, <a;c> também está.
def eh_transitiva(relacao):
    return all((a, d) in relacao
               for (a, b) in relacao
               for (c, d) in relacao
               if b == c)


# Mostra se a relação é reflexiva, simétrica e transitiva.
def classificar(conjunto, relacao):
    print(f"Reflexiva: {'sim' if eh_reflexiva(conjunto, relacao) else 'não'}")
    print(f"Simétrica: {'sim' if eh_simetrica(relacao) else 'não'}")
    print(f"Transitiva: {'sim' if eh_transitiva(relacao) else 'não'}")


# Executa um exemplo completo: R, fecho e classificação de ambos.
def exemplo(numero, conjunto, relacao):
    print("\n" + "=" * 50)
    print(f"EXEMPLO {numero}: A = {sorted(conjunto)}")
    print("=" * 50)
    mostrar("Relação R", conjunto, relacao)
    classificar(conjunto, relacao)

    fecho = fecho_transitivo(relacao)
    mostrar("Fecho-Transitivo(R)", conjunto, fecho)
    classificar(conjunto, fecho)
    print(f"\nR está contido no fecho? {relacao <= fecho}")


# Exemplo 1: A = {1, 2, 3, 4, 5}
# R = {<1;2>, <1;5>, <2;3>, <3;4>}
exemplo(1, {1, 2, 3, 4, 5}, {(1, 2), (1, 5), (2, 3), (3, 4)})

# Exemplo 2: A = {1, 2, 3, 4}, R = {<1;2>, <2;3>, <3;4>}
exemplo(2, {1, 2, 3, 4}, {(1, 2), (2, 3), (3, 4)})