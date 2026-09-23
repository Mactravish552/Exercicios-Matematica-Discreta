# Programa 2 - Guilherme de Campos - BD 1

# Aqui vai ser as entradas do usuário e um descretivo do programa.
print("para testar a tabela verdade (P^Q) ou (P^Q^R), digite True ou False para P, Q e R")
p = input("Diga se P é True ou False: ")
p = p.lower() == "true"
q = input("Diga se Q é True ou False: ")
q = q.lower() == "true"
r = input("Diga se R é True, False ou Null: ").lower()

#Esse if/else vai indentificar se a variável r é nula ou não, caso seja nula, ela vai receber o valor None, se não ela vai receber o valor True ou False.
if r == "null":
    r = None
else:
    r = r == "true"

# Já nesse if/else, se a variável r for diferente de None, ele vai imprimir o resultado da tabela verdade (P^Q^R), se não ele vai imprimir o resultado da tabela verdade (P^Q).
if r is not None:
    print(f"P: {p}, Q: {q}, R: {r}, P^Q^R: {p and q and r}")
else:
    print(f"P: {p}, Q: {q}, P^Q: {p and q}")
