notas = []

for i in range(5):
    nota = int(input('Digite um nome: '))
    notas.append(nota)
sum(notas)
media = sum(notas) / 5
print(media)