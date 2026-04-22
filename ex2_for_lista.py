# passo 1 e 2 :lista vazia e leitura de 5 nomes 
nomes = []
for _ in range(5):
    nome = input("Digite um nome: ")
    nomes.append(nome)

# passo 3: exibir os nomes em maiúsculo
print("\nNomes em maiúsculo:")
for nome in nomes:
        print(nome.upper())