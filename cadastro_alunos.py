def main():
    alunos = []  # Lista para armazenar os alunos
    
    print("=== SISTEMA DE CADASTRO DE ALUNOS ===")
    
    while True:
        print("\n" + "="*40)
        print("MENU PRINCIPAL")
        print("="*40)
        print("1. Cadastrar Novo Aluno")
        print("2. Listar Alunos Cadastrados")
        print("3. Buscar Aluno por Matrícula")
        print("4. Sair")
        print("="*40)
        
        opcao = input("Digite a opção desejada (1-4): ").strip()
        
        if opcao == "1":
            cadastrar_aluno(alunos)
        elif opcao == "2":
            listar_alunos(alunos)
        elif opcao == "3":
            buscar_aluno_por_matricula(alunos)
        elif opcao == "4":
            print("\nSaindo do sistema...")
            print("Obrigado por usar o Cadastro de Alunos Simplificado!")
            break
        else:
            print("\n❌ Opção inválida! Por favor, digite um número entre 1 e 4.")

def cadastrar_aluno(alunos):
    print("\n--- CADASTRAR NOVO ALUNO ---")
    
    nome = input("Digite o nome do aluno: ").strip()
    
    # Validação da matrícula com try-except
    try:
        matricula = int(input("Digite o número de matrícula: ").strip())
    except ValueError:
        print("\n❌ Erro: A matrícula deve ser um número inteiro válido!")
        return
    
    # Verificar se a matrícula já existe
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            print(f"\n❌ Erro: Já existe um aluno cadastrado com a matrícula {matricula}!")
            return
    
    curso = input("Digite o curso do aluno: ").strip()
    
    # Criar dicionário do aluno
    aluno = {
        "nome": nome,
        "matricula": matricula,
        "curso": curso
    }
    
    # Adicionar à lista
    alunos.append(aluno)
    print(f"\n✅ Aluno {nome} cadastrado com sucesso!")

def listar_alunos(alunos):
    print("\n--- LISTA DE ALUNOS CADASTRADOS ---")
    
    if not alunos:
        print("Nenhum aluno cadastrado no sistema.")
        return
    
    print(f"\nTotal de alunos cadastrados: {len(alunos)}")
    print("-" * 60)
    
    for i, aluno in enumerate(alunos, 1):
        print(f"Aluno {i}:")
        print(f"  Nome: {aluno['nome']}")
        print(f"  Matrícula: {aluno['matricula']}")
        print(f"  Curso: {aluno['curso']}")
        print("-" * 30)

def buscar_aluno_por_matricula(alunos):
    print("\n--- BUSCAR ALUNO POR MATRÍCULA ---")
    
    if not alunos:
        print("Nenhum aluno cadastrado no sistema.")
        return
    
    try:
        matricula_busca = int(input("Digite o número de matrícula para buscar: ").strip())
    except ValueError:
        print("\n❌ Erro: A matrícula deve ser um número inteiro válido!")
        return
    
    encontrado = False
    for aluno in alunos:
        if aluno["matricula"] == matricula_busca:
            print("\n✅ Aluno encontrado:")
            print(f"  Nome: {aluno['nome']}")
            print(f"  Matrícula: {aluno['matricula']}")
            print(f"  Curso: {aluno['curso']}")
            encontrado = True
            break
    
    if not encontrado:
        print(f"\n❌ Nenhum aluno encontrado com a matrícula {matricula_busca}.")

# Executar o programa
if __name__ == "__main__":
    main()