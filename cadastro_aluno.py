def cadastrar_aluno(nome, matricula, curso):
    aluno = {
        "nome": nome,
        "matricula": matricula,
        "curso": curso
    }
    return aluno
aluno1 = cadastrar_aluno("João Silva", "2025001", "Engenharia de Software")
print(aluno1)