from datetime import datetime

print("\n-------------------------------")
print("         CABEÇALHO GERAL         ")
print("-------------------------------")

aluno = {
    "nome": "Alonso dos Santos Silva",
    "disciplina": "Python Básico",
}

# Usando as F-STRINGS e acessando as chaves
print(f" Aluno(a): {aluno["nome"]}")
print(f" Disciplina: {aluno["disciplina"]}")

# Data atual formatada
data_formatada = datetime.now().strftime("%d/%m/%y")
print(f"Data {data_formatada}")


print("--------------------------------")

print("\n=== Estruturas de Dados: Listas - Aula 4 ===\n")

alunos = [
    "MARIA ROSÁRIO DE FÁTIMA DUARTE FERREIRA",
    "GABRIEL CARNEIRO BARROS",
    "LUIZ AUGUSTO XAVIER DE OLIVEIRA",
    "SEVERINO ITAMAR DA SILVA",
    "AMANDA CARDOSO RIBEIRO",
    "GABRIEL ALVES SABIA",
    "JULIANA BARBOSA FERREIRA",
    "ALEXANDRO HEITOR DOS SANTOS FERREIRA",
    "PEDRO CALDAS DE FARIAS",
    "GABRIELLA CUNHA MACIEL",
    "JULIO CESAR SOUZA RODRIGUES DOS SANTOS",
    "MIGUEL GUILHERME ALVES RODRIGUES",
    "LARA LORRANY GUEDES DIAS",
    "ALONSO DOS SANTOS SILVA",
    "PAULO VICTOR HAHN SIQUEIRA",
    "JESSICA CRISTINA GOMES PIMENTA DE OLIVEIRA",
    "DANIELLE MONTEIRO BRITO",
    "CARLOS HENRIQUE FELIX DA SILVA",
    "GABRIEL ANDRÉ DA SILVEIRA SILVA",
    "MIGUEL VÍTOR MENDES DA SILVA",
    "GUILHERME FEITOSA RODRIGUES DA SILVA",
    "MARIA LUIZA OLIVEIRA DE SÁ",
    "FRANCIELE MARIA FERREIRA",
    "ÁLEF CALEB AZEVEDO BRITO",
    "JOÃO FELLYPE ROCHA SANTANA",
    "PEDRO HENRIQUE ALVES BARBOSA RIBEIRO LEANDRO",
    "GILVANIR DOS SANTOS E SOUSA",
    "GABRIEL EVANGELISTA SILVA"
]

# Tratando os nomes
alunos = [a.title() for a in alunos]

# Quantidade inicial
total_inicial = len(alunos)

# Alunos que saíram
alunos_removidos = [
    "MARIA ROSÁRIO DE FÁTIMA DUARTE FERREIRA",
    "SEVERINO ITAMAR DA SILVA",
    "AMANDA CARDOSO RIBEIRO",
    "PEDRO CALDAS DE FARIAS",
    "MARIA LUIZA OLIVEIRA DE SÁ",
    "FRANCIELE MARIA FERREIRA",
    "ÁLEF CALEB AZEVEDO BRITO",
    "JOÃO FELLYPE ROCHA SANTANA",
    "DANIELLE MONTEIRO BRITO",
    "CARLOS HENRIQUE FELIX DA SILVA",
    "GUILHERME FEITOSA RODRIGUES DA SILVA",
    "JESSICA CRISTINA GOMES PIMENTA DE OLIVEIRA"
]

# Corrige os nomes removidos
alunos_removidos = [a.title() for a in alunos_removidos]

# Remove os alunos
for aluno in alunos_removidos:
    if aluno in alunos:
        alunos.remove(aluno)

# Ordena alfabeticamente
alunos.sort()

print("\n=== Alunos que Continuaram ===\n")

for posicao, aluno in enumerate(alunos, start=1):
    print(f"{posicao}º - {aluno}")

total_final = len(alunos)

print("\n========== RELATÓRIO ==========")
print(f"Total de alunos cadastrados: {total_inicial}")
print(f"Alunos que continuaram no curso: {total_final}")
print(f"Alunos removidos: {total_inicial - total_final}")
