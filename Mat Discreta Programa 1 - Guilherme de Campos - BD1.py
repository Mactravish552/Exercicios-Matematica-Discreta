# Programa 1 - Guilherme de Campos - BD 1

# Aqui vai ser as entradas do usuário e um descretivo do programa.
print("para testar a tabela verdade (P^Q), digite True ou False para P e Q")
p = input("Diga se P é True ou False: ")
p = p.lower() == "true"
q = input("Diga se Q é True ou False: ")
q = q.lower() == "true"

# Aqui o programa vai imprimir o resultado da tabela verdade (P^Q).
print(f"P: {p}, Q: {q}, P^Q: {p and q}")