#Os conjuntos A, B, C e D já são definidos.
print ("Conjunto A: {0, 1, 2, 3, 4}")
a={0, 1, 2, 3, 4}
print ("\nConjunto B: {5, 6, 7, 8, 9}")
b={5, 6, 7, 8, 9}
print ("\nConjunto C: {0, 2, 4, 6, 8}")
c={0, 2, 4, 6, 8}
print ("\nConjunto D: {1, 3, 5, 7, 9}")
d={1, 3, 5, 7, 9}

#O usuario deve escolher qual é a relação e com quais conjuntos.
conjunto1 = ""
conjunto2 = ""
conjuntos_validos = ["a", "b", "c", "d"]
operacao = ""
operacoes_validas = ["<", "<=", "R", ">=", ">"]

#O while continua enquanto o usuario não escolher dois conjuntos válidos e diferentes.
while (conjunto1 not in conjuntos_validos or conjunto2 not in conjuntos_validos):
    conjunto1 = input("\nEscolha o primeiro conjunto (A, B, C ou D): ").lower()
    conj1=conjunto1.upper()
    conjunto2 = input("\nEscolha o segundo conjunto (A, B, C ou D): ").lower()
    conj2=conjunto2.upper()

    if conjunto1 not in conjuntos_validos or conjunto2 not in conjuntos_validos:
        print("\nEscolha somente A, B, C ou D.")

#Substitui a escolha do usuario pelo conjunto correspondente.
conjuntos = {"a": a, "b": b, "c": c, "d": d}
conjunto1 = conjuntos[conjunto1]
conjunto2 = conjuntos[conjunto2]

#Tem a mesma lógica do while acima, mas para a operação entre os conjuntos.
while (operacao not in operacoes_validas):
    operacao = input("\nEscolha a relação entre os conjuntos (<, <=, R, >=, >): ").upper()

    if operacao not in operacoes_validas:
        print("\nEscolha somente <, <=, R, >= ou >")

#Essa função vai voltar a relação entre os elementos dos conjuntos dependendo da operação escolhida.
#Ex: Se a operação for "<", vai retornar A<B para o código.
def verificar_relacao(elemento1, elemento2):
    if operacao == "<":
        return elemento1 < elemento2
    if operacao == "<=":
        return elemento1 <= elemento2
    if operacao == "R":
        return elemento1 == elemento2
    if operacao == ">=":
        return elemento1 >= elemento2
    return elemento1 > elemento2

elementos_conjunto1 = sorted(conjunto1)
elementos_conjunto2 = sorted(conjunto2)

#Imprime a tabela de relação entre os elementos dos conjuntos 1 e 2, de acordo com a operação selecionada.
print(f"\n{conj1} = {conjunto1} {operacao} {conj2} = {conjunto2}")
print("\n\n    " + " ".join(f"{elemento:>2}" for elemento in elementos_conjunto2))
print("---+" + "---" * len(elementos_conjunto2))

matriz_relacao = [
    [1 if verificar_relacao(elemento1, elemento2) else 0
     for elemento2 in elementos_conjunto2]
    for elemento1 in elementos_conjunto1]

for elemento1, linha in zip(elementos_conjunto1, matriz_relacao):
    print(f"{elemento1:>2} | " + "  ".join(map(str, linha)))

#Vai separar a quantidade de 1 por linha e por coluna.
quantidade_por_linha = [sum(linha) for linha in matriz_relacao]
quantidade_por_coluna = [sum(linha[coluna] for linha in matriz_relacao) for coluna in range(len(elementos_conjunto2))]

#Vai verificar se a relação é funcional, injetora, total e sobrejetora.
funcional = all(quantidade <= 1 for quantidade in quantidade_por_linha)
injetora = all(quantidade <= 1 for quantidade in quantidade_por_coluna)
total = all(quantidade >= 1 for quantidade in quantidade_por_linha)
sobrejetora = all(quantidade >= 1 for quantidade in quantidade_por_coluna)

#Imprimi a classificação da relação.
print("\nClassificação da relação:")
print(f"Funcional: {'sim' if funcional else 'não'}")
print(f"Injetora: {'sim' if injetora else 'não'}")
print(f"Total: {'sim' if total else 'não'}")
print(f"Sobrejetora: {'sim' if sobrejetora else 'não'}")