# passo 1 :Perguntar quantas notas 
quantidade_notas = int(input("Quantas notas você deseja digitar? "))

# passo 2: variavel para acumular a soma
soma = 0

# passo 3: Ler cada nota
for i in range(quantidade_notas):
    nota = float(input(f"Digite a nota {i + 1}: "))
    soma += nota
# passo 4: Calcular a média
media = soma / quantidade_notas
# passo 5: Exibir a média
print(f"A média das notas é: {media:.2f}")

# passo 6: verificar aprovação
if media >= 7:
    print("Aprovado!")
else:
    print("Reprovado!foque mais nos estudos!")