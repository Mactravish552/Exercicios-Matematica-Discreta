# Programa 3 - Guilherme de Campos - BD 1

# Aqui vai ser as entradas do usuário e um descretivo do programa.
print("para testar a tabela verdade (P Q) ou (P Q R), digite True ou False para P, Q e R e se tem uma negação (¬) e se é uma conjunção (^) ou disjunção (v) ou se é uma condicional (→) ou bicondicional (↔)")

p = input("Diga se P é True ou False: ")
p = p.lower() == "true"
pNeg = input("\nDiga se P tem uma negação (¬) ou não (Digite somente '¬' ou não coloque nada): ")

q = input("\nDiga se Q é True ou False: ")
q = q.lower() == "true"
qNeg = input("\nDiga se Q tem uma negação (¬) ou não (Digite somente '¬' ou não coloque nada): ")

r = input("\nDiga se R é True, False ou Null: ").lower()


#Esse if/else vai indentificar se a variável r é nula ou não, caso seja nula, ela vai receber o valor None, se não ela vai receber o valor True ou False.
if r == "null":
    r = None
else:
    r = r == "true"
    # Se r não for nulo vai perguntar se r tem uma negação (¬).
    rNeg = input("\nDiga se R tem uma negação (¬) ou não (Digite somente '¬' ou não coloque nada): ")

#Vai ver se tem alguma negação (¬), se tiver, vai invertir o valor de p, q e/ou r.
if pNeg == "¬":
    p = not p

if qNeg == "¬":
    q = not q

if r is not None and rNeg == "¬":
    r = not r

#Aqui vai ver se a operação é uma conjunção (^) ou disjunção (v) ou se é uma condicional (→) ou bicondicional (↔).

opcoes = ("^", "v", "→", "↔")
op1 = input("\nDiga se P para Q é uma conjunção (^) ou disjunção (v) ou se é uma condicional (→) ou bicondicional (↔): ")

while op1 not in opcoes:
    print("Valor inválido. Digite somente ^, v, → ou ↔.")
    op1 = input("Digite o conectivo: ")

#Se r não for nulo, vai perguntar qual é a operação entre Q e R.
if r is not None:
    op2 = input("\nDiga se Q para R é uma conjunção (^) ou disjunção (v) ou se é uma condicional (→) ou bicondicional (↔): ")

    while op2 not in opcoes:
        print("Valor inválido. Digite somente ^, v, → ou ↔.")
        op2 = input("Digite o conectivo: ")

#Essa função vai calcular a operação entre dois valores booleanos, dependendo do operador que foi passado.
def calcular_operacao(valor1, valor2, operador):
    if operador == "^":
        return valor1 and valor2
    if operador == "v":
        return valor1 or valor2
    if operador == "→":
        return (not valor1) or valor2
    return valor1 == valor2

#Essa função vai transformar True em V e False em F.
def mostrar_valor(valor):
    return "V" if valor else "F"

#Aqui vai pegar os valores de p, q e r e vai calcular a operação entre elesutilizando a função calcular_operacao. E vai imprimir a tabela verdade da linha que condiz com os valores que foram passados.
#Se r não for nulo.
if r is not None:
    print(f"\nOperação: P{op1}Q{op2}R")
    resultado_qr = calcular_operacao(q, r, op2)
    resultado_final = calcular_operacao(p, resultado_qr, op1)
    print("P | Q | R | Q" + op2 + "R | P" + op1 + "(Q" + op2 + "R)")
    print("--+---+---+-----+---------")
    print(f"{mostrar_valor(p)} | {mostrar_valor(q)} | {mostrar_valor(r)} |"
          f" {mostrar_valor(resultado_qr):^3} | {mostrar_valor(resultado_final):^8}")

#Se r for nulo.
else:
    print(f"\nOperação: P{op1}Q")
    print("P | Q | P" + op1 + "Q")
    print("--+---+-----")
    resultado_final = calcular_operacao(p, q, op1)
    print(f"{mostrar_valor(p)} | {mostrar_valor(q)} | {mostrar_valor(resultado_final):^4}")
