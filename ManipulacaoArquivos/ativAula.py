# # arquivo = open("CC:\\Users\\Aluno\\Downloads\\abcd\\dados.txt")

# # conteudo = arquivo.readlines()

# # print(conteudo)

# # texto = 10
# # nome = input("Digite um nome: ")
# # arquivo.write(f"Nome do Usuário: {nome}\n")

# # arquivo.close()

# # Solicita 3 frutas ao usuário
# arquivo = open("frutas.txt", "w")
# for i in range(1, 4):
#     fruta = input("Digite o nome de uma fruta: ")
#     arquivo.write(f"Eu adoro a fruta: {fruta}\n")
# arquivo.close()

# # Exibe o resultado
# # arquivo = open("frutas.txt", "r")
# # conteudo = arquivo.readlines()
# # print(conteudo)
# # arquivo.close()

# # Solicita mais 3
# arquivo = open("frutas.txt", "a")
# for i in range(1, 4):
#     fruta = input("Digite o nome de uma fruta: ")
#     arquivo.write(f"Eu adoro a fruta: {fruta}\n")
# arquivo.close()

# # Exibe novamente.
# # arquivo = open("frutas.txt", "r")
# # conteudo = arquivo.readlines()
# # print(conteudo)
# # arquivo.close()

# arquivo = open("frutas.txt", "w")
# arquivo.write("Desculpe, esqueci tudo!")
# arquivo.close()

# arquivo = open("frutas.txt", "r")
# conteudo = arquivo.readlines()
# print(conteudo)
# arquivo.close()

# 2 ------------------------------------------------- EXERCICIO 2

arquivo = open("compras.txt", "w")
for i in range(1, 6):
    item = input(f"Digite o item número {i} da lista de compras (5): ")
    arquivo.write(f"{i} - {item}\n")
arquivo.close()

arquivo = open("compras.txt", "r")
conteudo = arquivo.readlines()
print(conteudo)
arquivo.close()

decisaoUsuario = 0
decisaoUsuario = int(input(
"""Deseja adicionais mais itens? 
1. Sim
2. Não                       
"""))

if(decisaoUsuario == 1):
    qtdAdicionar = int(input("Quantos mais? "))
    arquivo = open("compras.txt", "a")
    for cont in range(0, qtdAdicionar):
        item = input("Digite o próximo item da lista de compras: ")
        arquivo.write(f"{5+cont} - {item}\n")
    arquivo.close()
    print("Exibindo lista: ")
    arquivo = open("compras.txt", "r")
    conteudo = arquivo.readlines()
    print(conteudo)
    arquivo.close()
elif(decisaoUsuario == 2):
    print("Encerrando lista.")
    arquivo = open("compras.txt", "r")
    conteudo = arquivo.readlines()
    print(conteudo)
    arquivo.close()

