presentes = []
for i in range(20):
    nome = input("Digite o nome do aluno presente: ")
    presentes.append(nome)

pesquisa = input("Digite o nome do aluno para pesquisar: ")
if pesquisa in presentes:
    print("Aluno presente.")
else:
    print("Aluno ausente.")