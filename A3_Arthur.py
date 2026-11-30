from datetime import datetime

# ==============================================================================
# INÍCIO DA PARTE 1 - PESSOA 1 (Classes Base, Estruturas e Menu)
# ==============================================================================
class Curso:
    def __init__(self, cod, nome):
        self.cod = cod
        self.nome = nome

    def __str__(self):
        return f"[{self.cod}] {self.nome}"


class Disciplina:
    def __init__(self, cod, nome):
        self.cod = cod
        self.nome = nome

    def __str__(self):
        return f"[{self.cod}] {self.nome}"


class Professor:
    def __init__(self, mat, nome, disc, curso):
        self.mat = mat
        self.nome = nome
        self.disc = disc
        self.curso = curso

    def __str__(self):
        return f"[{self.mat}] {self.nome} | {self.disc.nome} ({self.curso.nome})"


class Nota:
    def __init__(self, aluno, disc, valor):
        self.aluno = aluno
        self.disc = disc
        self.valor = valor


class Aluno:
    def __init__(self, mat, nome, curso):
        self.mat = mat
        self.nome = nome
        self.cursos = [curso]
        self.notas = {}

    def media(self):
        if not self.notas:
            return 0.0
        return sum(n.valor for n in self.notas.values()) / len(self.notas)

    def aprovadas(self):
        return [n for n in self.notas.values() if n.valor >= 7.0]

    def __str__(self):
        nomes_cursos = ", ".join(c.nome for c in self.cursos)
        return f"[{self.mat}] {self.nome} | Cursos: {nomes_cursos}"


cursos = {}
disciplinas = {}
professores = {}
alunos = {}

while True:
    print("\n1-Curso \n2-Disciplina \n3-Professor \n4-Aluno \n5-Notas \n6-Relatórios \n0-Sair")
    op = input("Escolha: ")
# ==============================================================================
# FIM DA PARTE 1
# ==============================================================================


# ==============================================================================
# INÍCIO DA PARTE 2 - PESSOA 2 (Cadastros Base)
# ==============================================================================
    if op == "1":
        c = input("Cód. Curso: ")
        nome = input("Nome: ")
        cursos[c] = Curso(c, nome)

    elif op == "2":
        c = input("Cód. Disciplina: ")
        nome = input("Nome: ")
        disciplinas[c] = Disciplina(c, nome)

    elif op == "3":
        m = input("Matrícula: ")
        n = input("Nome: ")
        d = input("Cód. Disc: ")
        c = input("Cód. Curso: ")
        if d in disciplinas and c in cursos:
            professores[m] = Professor(m, n, disciplinas[d], cursos[c])
        else:
            print("Curso ou Disciplina inválidos!")
# ==============================================================================
# FIM DA PARTE 2
# ==============================================================================


# ==============================================================================
# INÍCIO DA PARTE 3 - PESSOA 3 (Alunos, Notas, Recuperação e Certificado)
# ==============================================================================
    elif op == "4":
        m = input("Matrícula: ")
        n = input("Nome: ")
        c = input("Cód. Curso: ")
        if c not in cursos:
            print("Curso inválido!")
        elif m in alunos:
            if cursos[c] not in alunos[m].cursos:
                alunos[m].cursos.append(cursos[c])
        else:
            alunos[m] = Aluno(m, n, cursos[c])

    elif op == "5":
        m = input("Matrícula Aluno: ")
        d = input("Cód. Disciplina: ")
        if m not in alunos or d not in disciplinas:
            print("Aluno ou Disciplina inválidos!")
            continue

        al = alunos[m]
        valor = float(input("Nota: "))
        al.notas[d] = Nota(al, disciplinas[d], valor)

        med = al.media()
        print(f"Média Geral: {med:.1f}")

        if med >= 7:
            print("Situação: APROVADO!")
        elif med >= 4:
            print("RECUPERAÇÃO! Notas insuficientes (< 7):")
            insuf = [n for n in al.notas.values() if n.valor < 7]
            for n in insuf:
                print(f" - [{n.disc.cod}] {n.disc.nome}: {n.valor}")

            if input("Alterar nota? (s/n): ").lower() == "s":
                cod_alt = input("Cód. Disciplina: ")
                if cod_alt in al.notas and al.notas[cod_alt].valor < 7:
                    al.notas[cod_alt].valor = float(input("Nova nota: "))
        else:
            print("Situação: REPROVADO NO CURSO!")

        if len(al.aprovadas()) >= 2:
            cursos_str = ", ".join(c.nome for c in al.cursos)
            print(f"\n🎓 CERTIFICADO: {al.nome} concluiu {cursos_str} em {datetime.now():%d/%m/%Y}!")
# ==============================================================================
# FIM DA PARTE 3
# ==============================================================================


# ==============================================================================
# INÍCIO DA PARTE 4 - PESSOA 4 (Relatórios e Encerramento)
# ==============================================================================
    elif op == "6":
        r = input("1-Geral | 2-Por Curso | 3-Por Disciplina | 4-Individual: ")
        if r == "1":
            secoes = [
                ("ALUNOS", alunos),
                ("PROFESSORES", professores),
                ("CURSOS", cursos),
                ("DISCIPLINAS", disciplinas)
            ]
            for t, dic in secoes:
                print(f"\n--- {t} ---")
                if not dic:
                    print("Vazio")
                else:
                    for v in dic.values():
                        print(v)

        elif r == "2":
            for c in cursos.values():
                lista = [a.nome for a in alunos.values() if c in a.cursos]
                print(f"\nCurso {c.nome}: {lista}")

        elif r == "3":
            for d in disciplinas.values():
                lista = [a.nome for a in alunos.values() if d.cod in a.notas]
                print(f"\nDisciplina {d.nome}: {lista}")

        elif r == "4":
            al = alunos.get(input("Matrícula: "))
            if al:
                cursos_nomes = [c.nome for c in al.cursos]
                print(f"\nAluno: {al.nome} | Cursos: {cursos_nomes} | Média: {al.media():.1f}")
                for n in al.notas.values():
                    print(f" - {n.disc.nome}: {n.valor}")
                if len(al.aprovadas()) >= 10:
                    print(f"Certificado emitido em {datetime.now():%d/%m/%Y}")
            else:
                print("Aluno não encontrado!")

    elif op == "0":
        break