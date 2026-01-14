salas = [
    [
        "Maria",
        "Helena",
    ],
    [
        "Elaine",
    ],
    [
        "Luiz",
        "João",
        "Eduarda",
    ],
]

print(salas[1][0])
print(salas[0][1])
print(salas[2][2])
print(salas[2][2])


for sala in salas:
    print(f"Sala: {sala}")

    for alunos in sala:
        print(f"Os alunos presentes são: {alunos}")
