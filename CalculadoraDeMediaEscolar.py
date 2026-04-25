# Inicio
relatorio_final = "" # Variável para acumular o relatório final de todos os alunos

print(" configuração inicial") # Configurações iniciais
materia_input = input("Digite as disciplinas separadas por virgula: ") # Exemplo: Português, Matemática, História
materias = materia_input.split(",") # Define que as materias serão separadas por vírgula e cria uma lista

qtd_notas = int(input("Quantas notas serão digitadas por disciplina? ")) # Pergunta ao usuário quantas notas serão digitadas por disciplina e converte a resposta para um número inteiro

# Coleta de dados
while True: # Cria um laço até o usuário digitar "sair"
    print("\n Nome do aluno ou número da chamada ")
    nome = input(" Digite o nome do aluno ou número da chamada (ou 'sair' para encerrar): ")
    if nome.lower() == "sair": # Verifica se o usuário digitou "sair" (ignorando maiúsculas/minúsculas) e, se sim, encerra o laço
        break

    detalhes_do_aluno = f"Aluno: {nome} " # Variável para acumular o nome do aluno

    for m in materias:  # laço para cada matéria na lista de matérias
        soma_notas_materia = 0
        print(f" Lançando notas de {m}:")
        
        for i in range(qtd_notas): # laço para cada nota a ser digitada, baseado na quantidade de notas definida pelo usuário
            nota = float(input(f" Digite a nota {i+1}: "))
            soma_notas_materia = soma_notas_materia + nota

        # CÁLCULOS (Devem estar alinhados com o 'for m in materias')
        media_materia = soma_notas_materia / qtd_notas
        
        if media_materia >= 7: # Define que a média para aprovação é 7 ou mais
            resultado = "Aprovado"
        else: # Se a média for menor que 7, o resultado é "Reprovado"
            resultado = "Reprovado"

        # Guarda o resultado desta materia
        detalhes_do_aluno = detalhes_do_aluno + f" - {m}: {media_materia:.1f} ({resultado}) "

    # Acumula o aluno no relatório final (Fora do laço das matérias, dentro do while)
    relatorio_final = relatorio_final + detalhes_do_aluno + "\n"

# Encerramento do programa
print("\n Relatório final detalhado: ") # Imprime o relatório final detalhado de todos os alunos
if relatorio_final == "": # Verifica se o relatório final está vazio (ou seja, nenhum aluno foi registrado) e, se sim, imprime uma mensagem indicando que nenhum aluno foi registrado
    print("Nenhum aluno foi registrado.") 
else: # Se o relatório final não estiver vazio, imprime o relatório final acumulado de todos os alunos
    print(relatorio_final)