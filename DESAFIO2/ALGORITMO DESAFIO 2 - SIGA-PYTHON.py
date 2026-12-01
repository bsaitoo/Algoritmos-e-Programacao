
# ============================================================
# Disciplina  : Algoritmo e Lógica de Programação
# Professor   : André Olímpio
# Desafio 2° bimestre - SIGA-PYTHON
# Tema 1 - Etapas 1 e 2
# ============================================================

# Lista global que armazena todos os estudantes cadastrados
estudantes = []


def exibir_menu():  # FUNÇÃO: Menu principal
    print("\n====================================")
    print("        SIGA-PYTHON")
    print("        MENU PRINCIPAL")
    print("====================================")
    print("1 - Cadastrar estudante")
    print("2 - Listar estudantes")
    print("3 - Registrar notas")
    print("4 - Consultar desempenho individual")
    print("5 - Consultar resumo da turma")
    print("6 - Alterar cadastro")
    print("7 - Excluir estudante")
    print("8 - Visualizar matriz de notas")
    print("9 - Consultar análise estatística")
    print("10 - Consultar ranking acadêmico")
    print("11 - Realizar busca recursiva")
    print("12 - Consultar média por recursividade")
    print("13 - Gerar relatório consolidado")
    print("0 - Encerrar aplicação")
    print("====================================")


def buscar_estudante(matricula):  # FUNÇÃO: Buscar estudante pela matrícula
    """
    Parâmetro: matrícula do estudante.
    Retorno: dicionário do estudante encontrado ou None.
    """
    for estudante in estudantes:
        if estudante["matricula"] == matricula:
            return estudante

    return None


def cadastrar_estudante():  # FUNÇÃO: Cadastrar estudante
    print("\n===== CADASTRO DE ESTUDANTE =====")

    matricula = input("Informe a matrícula: ").strip()

    if matricula == "":
        print("A matrícula não pode ficar vazia!")
        return

    if buscar_estudante(matricula) is not None:
        print("Já existe um estudante com essa matrícula!")
        return

    nome = input("Informe o nome completo: ").strip()

    if nome == "":
        print("O nome não pode ficar vazio!")
        return

    while True:
        try:
            idade = int(input("Informe a idade: "))

            if idade > 0:
                break
            else:
                print("A idade deve ser um número positivo!")

        except ValueError:
            print("Informe uma idade válida!")

    turma = input("Informe a turma: ").strip()

    if turma == "":
        print("O nome da turma é obrigatório!")
        return

    # Estrutura composta para armazenar os dados do estudante
    estudante = {
        "matricula": matricula,
        "nome": nome,
        "idade": idade,
        "turma": turma,
        "notas": [None, None, None]
    }

    estudantes.append(estudante)

    print("\nEstudante cadastrado com sucesso!")


def listar_estudantes():  # FUNÇÃO: Listar estudantes
    print("\n===== LISTA DE ESTUDANTES =====")

    if len(estudantes) == 0:
        print("Não existem estudantes cadastrados.")
        return

    for estudante in estudantes:
        print("------------------------------------")
        print("Matrícula:", estudante["matricula"])
        print("Nome:", estudante["nome"])
        print("Idade:", estudante["idade"])
        print("Turma:", estudante["turma"])

    print("------------------------------------")
    print("Total de estudantes:", len(estudantes))


def registrar_notas():  # FUNÇÃO: Registrar ou atualizar notas
    print("\n===== REGISTRO DE NOTAS =====")

    matricula = input("Informe a matrícula do estudante: ").strip()
    estudante = buscar_estudante(matricula)

    if estudante is None:
        print("Estudante não encontrado.")
        return

    # Verifica se já existem notas registradas
    if estudante["notas"][0] is not None:
        print("\nO estudante já possui notas registradas.")

        confirmacao = input(
            "Deseja atualizar as notas? (S/N): "
        ).strip().upper()

        if confirmacao != "S":
            print("Atualização cancelada.")
            return

    novas_notas = []

    for i in range(3):
        while True:
            try:
                nota = float(
                    input(f"Informe a Nota {i + 1} (0 a 10): ")
                    .replace(",", ".")
                )

                if 0 <= nota <= 10:
                    novas_notas.append(nota)
                    break
                else:
                    print("A nota deve estar entre 0 e 10!")

            except ValueError:
                print("Informe um valor numérico válido!")

    estudante["notas"] = novas_notas

    print("\nNotas registradas com sucesso!")


def calcular_media(notas):  # FUNÇÃO: Calcular média aritmética
    """
    Parâmetro: lista contendo três notas.
    Retorno: média aritmética das notas.
    """
    media = sum(notas) / 3
    return media


def classificar_situacao(media):  # FUNÇÃO: Classificar situação acadêmica
    """
    Parâmetro: média final do estudante.
    Retorno: situação acadêmica correspondente.
    """
    if media >= 7:
        return "APROVADO"
    elif media >= 5:
        return "RECUPERAÇÃO"
    else:
        return "REPROVADO"


def consultar_desempenho():  # FUNÇÃO: Consultar desempenho individual
    print("\n===== DESEMPENHO ACADÊMICO =====")

    matricula = input("Informe a matrícula do estudante: ").strip()

    estudante = buscar_estudante(matricula)

    if estudante is None:
        print("Estudante não encontrado!")
        return

    notas = estudante["notas"]

    if None in notas:
        print("O estudante ainda não possui as três notas registradas!")
        return

    media = calcular_media(notas)
    situacao = classificar_situacao(media)

    print("\n====================================")
    print("       DESEMPENHO ACADÊMICO")
    print("====================================")
    print("Matrícula:", estudante["matricula"])
    print("Estudante:", estudante["nome"])
    print("Turma:", estudante["turma"])

    for i in range(3):
        print(f"Nota {i + 1}: {notas[i]}")

    print(f"Média Final: {media:.2f}")
    print("Situação:", situacao)
    print("====================================")


def resumo_turma():  # FUNÇÃO: Gerar resumo geral da turma
    print("\n===== RESUMO GERAL DA TURMA =====")

    turma = input("Informe o nome da turma: ").strip()

    if turma == "":
        print("Informe o nome da turma!")
        return

    total_estudantes = 0
    avaliacoes_completas = 0

    aprovados = 0
    recuperacao = 0
    reprovados = 0

    soma_medias = 0

    for estudante in estudantes:
        if estudante["turma"].lower() == turma.lower():
            total_estudantes += 1
            notas = estudante["notas"]

            if None not in notas:
                avaliacoes_completas += 1

                media = calcular_media(notas)
                soma_medias += media

                situacao = classificar_situacao(media)

                if situacao == "APROVADO":
                    aprovados += 1
                elif situacao == "RECUPERAÇÃO":
                    recuperacao += 1
                else:
                    reprovados += 1

    print("\n====================================")
    print("       RESUMO DA TURMA")
    print("====================================")
    print("Turma:", turma)
    print("Total de estudantes:", total_estudantes)
    print("Avaliações completas:", avaliacoes_completas)
    print("Aprovados:", aprovados)
    print("Em recuperação:", recuperacao)
    print("Reprovados:", reprovados)

    if avaliacoes_completas > 0:
        media_geral = soma_medias / avaliacoes_completas
        print(f"Média geral: {media_geral:.2f}")
    else:
        print("Média geral: Não disponível (sem avaliações completas).")

    print("====================================")


# ============================================================
# ETAPA 2 - NOVAS FUNCIONALIDADES
# ============================================================


def alterar_cadastro():  # FUNÇÃO: Alterar cadastro do estudante
    print("\n===== ALTERAR CADASTRO =====")

    matricula = input("Informe a matrícula do estudante: ").strip()

    estudante = buscar_estudante(matricula)

    if estudante is None:
        print("Estudante não encontrado!")
        return

    print("\nDados atuais do estudante:")
    print("Nome:", estudante["nome"])
    print("Idade:", estudante["idade"])
    print("Turma:", estudante["turma"])

    novo_nome = input("\nInforme o novo nome: ").strip()

    if novo_nome == "":
        print("O nome não pode ficar vazio!")
        return

    while True:
        try:
            nova_idade = int(input("Informe a nova idade: "))

            if nova_idade > 0:
                break
            else:
                print("A idade deve ser um número positivo!")

        except ValueError:
            print("Informe uma idade válida!")

    nova_turma = input("Informe a nova turma: ").strip()

    if nova_turma == "":
        print("O nome da turma é obrigatório!")
        return

    # A matrícula e as notas são preservadas na alteração
    estudante["nome"] = novo_nome
    estudante["idade"] = nova_idade
    estudante["turma"] = nova_turma

    print("\nCadastro atualizado com sucesso!")


def excluir_estudante():  # FUNÇÃO: Excluir estudante
    print("\n===== EXCLUIR ESTUDANTE =====")

    matricula = input("Informe a matrícula do estudante: ").strip()

    estudante = buscar_estudante(matricula)

    if estudante is None:
        print("Estudante não encontrado!")
        return

    print("\nEstudante:", estudante["nome"])
    print("Matrícula:", estudante["matricula"])

    confirmacao = input(
        "Deseja realmente excluir este estudante? (S/N): "
    ).strip().upper()

    if confirmacao == "S":
        # Remove o cadastro e as notas armazenadas nele
        estudantes.remove(estudante)
        print("\nEstudante excluído com sucesso!")
    else:
        print("\nExclusão cancelada.")


def gerar_matriz_notas():  # FUNÇÃO: Gerar matriz de notas
    """
    Parâmetros: nenhum.
    Retorno: matriz de notas e lista auxiliar de matrículas.

    A matriz é construída a partir dos cadastros existentes,
    sem criar uma segunda fonte de armazenamento das notas.
    """
    matriz = []
    matriculas = []

    for estudante in estudantes:
        if None not in estudante["notas"]:
            matriz.append(estudante["notas"])
            matriculas.append(estudante["matricula"])

    return matriz, matriculas


def visualizar_matriz():  # FUNÇÃO: Visualizar matriz de notas
    print("\n===== MATRIZ DE NOTAS =====")

    matriz, matriculas = gerar_matriz_notas()

    if len(matriz) == 0:
        print("Não existem estudantes com avaliações completas.")
        return

    print("\nMatriz de avaliações:")
    print("Matrícula       Nota 1    Nota 2    Nota 3")

    for i in range(len(matriz)):
        print(
            f"{matriculas[i]:<15}"
            f"{matriz[i][0]:<10.2f}"
            f"{matriz[i][1]:<10.2f}"
            f"{matriz[i][2]:<10.2f}"
        )

    # Percorre as colunas para calcular os indicadores de cada avaliação
    print("\n===== INDICADORES POR AVALIAÇÃO =====")

    for coluna in range(3):
        soma_notas = 0
        maior_nota = matriz[0][coluna]
        menor_nota = matriz[0][coluna]

        for linha in range(len(matriz)):
            nota = matriz[linha][coluna]

            soma_notas += nota

            if nota > maior_nota:
                maior_nota = nota

            if nota < menor_nota:
                menor_nota = nota

        media_nota = soma_notas / len(matriz)

        print(f"\nAvaliação {coluna + 1}:")
        print(f"Média: {media_nota:.2f}")
        print(f"Maior nota: {maior_nota:.2f}")
        print(f"Menor nota: {menor_nota:.2f}")


def obter_estudantes_avaliados():  # FUNÇÃO: Obter estudantes avaliados
    """
    Parâmetros: nenhum.
    Retorno: lista com estudantes que possuem três notas.
    """
    avaliados = []

    for estudante in estudantes:
        if None not in estudante["notas"]:
            avaliados.append(estudante)

    return avaliados


def consultar_analise_estatistica():  # FUNÇÃO: Análise estatística
    print("\n===== ANÁLISE ESTATÍSTICA =====")

    avaliados = obter_estudantes_avaliados()

    if len(avaliados) == 0:
        print("Não existem estudantes avaliados.")
        print("Não é possível gerar os indicadores estatísticos.")
        return

    medias = []

    aprovados = 0
    recuperacao = 0
    reprovados = 0

    for estudante in avaliados:
        media = calcular_media(estudante["notas"])
        medias.append(media)

        situacao = classificar_situacao(media)

        if situacao == "APROVADO":
            aprovados += 1
        elif situacao == "RECUPERAÇÃO":
            recuperacao += 1
        else:
            reprovados += 1

    quantidade = len(avaliados)

    media_geral = sum(medias) / quantidade
    maior_media = max(medias)
    menor_media = min(medias)

    taxa_aprovacao = (aprovados / quantidade) * 100
    taxa_recuperacao = (recuperacao / quantidade) * 100
    taxa_reprovacao = (reprovados / quantidade) * 100

    desvio_extremos = maior_media - menor_media

    print("\n====================================")
    print("       INDICADORES ESTATÍSTICOS")
    print("====================================")
    print(f"Estudantes avaliados: {quantidade}")
    print(f"Média geral: {media_geral:.2f}")
    print(f"Maior média: {maior_media:.2f}")
    print(f"Menor média: {menor_media:.2f}")
    print(f"Taxa de aprovação: {taxa_aprovacao:.2f}%")
    print(f"Taxa de recuperação: {taxa_recuperacao:.2f}%")
    print(f"Taxa de reprovação: {taxa_reprovacao:.2f}%")
    print(f"Desvio entre extremos: {desvio_extremos:.2f}")
    print("====================================")


def consultar_ranking():  # FUNÇÃO: Gerar ranking acadêmico
    print("\n===== RANKING ACADÊMICO =====")

    avaliados = obter_estudantes_avaliados()

    if len(avaliados) == 0:
        print("Não existem estudantes avaliados para gerar o ranking.")
        return

    # Cria uma nova lista para não modificar a ordem dos cadastros originais
    ranking = []

    for estudante in avaliados:
        media = calcular_media(estudante["notas"])

        ranking.append({
            "matricula": estudante["matricula"],
            "nome": estudante["nome"],
            "media": media,
            "situacao": classificar_situacao(media)
        })

    # Ordena pela maior média e, em caso de empate, pelo nome
    ranking.sort(
        key=lambda estudante: (
            -estudante["media"],
            estudante["nome"].casefold()
        )
    )

    print("\n============================================================")
    print("                  RANKING DE DESEMPENHO")
    print("============================================================")

    print(
        f"{'Posição':<10}"
        f"{'Matrícula':<15}"
        f"{'Nome':<22}"
        f"{'Média':<10}"
        f"{'Situação'}"
    )

    for i in range(len(ranking)):
        estudante = ranking[i]

        print(
            f"{i + 1:<10}"
            f"{estudante['matricula']:<15}"
            f"{estudante['nome']:<22}"
            f"{estudante['media']:<10.2f}"
            f"{estudante['situacao']}"
        )

    print("============================================================")


def buscar_estudante_recursivo(lista_estudantes, matricula, indice):
    """
    Parâmetros:
    lista_estudantes: lista de estudantes.
    matricula: matrícula que será procurada.
    indice: posição atual da busca.

    Retorno: estudante encontrado ou None.

    A função verifica um estudante por chamada e utiliza
    a recursividade para avançar até o final da lista.
    """

    # Caso-base: chegou ao final da lista sem encontrar a matrícula
    if indice >= len(lista_estudantes):
        return None

    # Verifica se a matrícula corresponde ao estudante atual
    if lista_estudantes[indice]["matricula"] == matricula:
        return lista_estudantes[indice]

    # Chamada recursiva: continua a busca na próxima posição
    return buscar_estudante_recursivo(
        lista_estudantes,
        matricula,
        indice + 1
    )


def realizar_busca_recursiva():  # FUNÇÃO: Realizar busca recursiva
    print("\n===== BUSCA RECURSIVA =====")

    matricula = input("Informe a matrícula do estudante: ").strip()

    # Busca utilizando a função convencional
    resultado_convencional = buscar_estudante(matricula)

    # Busca utilizando a função recursiva
    resultado_recursivo = buscar_estudante_recursivo(
        estudantes,
        matricula,
        0
    )

    print("\n===== RESULTADO DA BUSCA =====")

    if resultado_recursivo is not None:
        print("Estudante encontrado!")
        print("Matrícula:", resultado_recursivo["matricula"])
        print("Nome:", resultado_recursivo["nome"])
        print("Idade:", resultado_recursivo["idade"])
        print("Turma:", resultado_recursivo["turma"])
    else:
        print("Estudante não encontrado!")

    # Compara os resultados das duas estratégias de busca
    if resultado_convencional is resultado_recursivo:
        print("\nAs duas buscas apresentaram o mesmo resultado.")
    else:
        print("\nAs buscas apresentaram resultados diferentes.")


def somar_medias_recursivo(medias):
    """
    Parâmetro: lista de médias dos estudantes.
    Retorno: soma de todas as médias utilizando recursividade.

    Caso-base: quando a lista estiver vazia, retorna zero.
    """

    if len(medias) == 0:
        return 0

    # Soma o primeiro elemento ao resultado da chamada recursiva
    return medias[0] + somar_medias_recursivo(medias[1:])


def consultar_media_recursividade():  # FUNÇÃO: Consultar média por recursividade
    print("\n===== MÉDIA POR RECURSIVIDADE =====")

    avaliados = obter_estudantes_avaliados()

    if len(avaliados) == 0:
        print("Não existem estudantes com avaliações completas.")
        print("Não é possível calcular a média geral.")
        return

    medias = []

    for estudante in avaliados:
        media = calcular_media(estudante["notas"])
        medias.append(media)

    # A soma das médias é calculada por chamadas recursivas
    soma_medias = somar_medias_recursivo(medias)

    media_geral = soma_medias / len(medias)

    print("\nQuantidade de estudantes avaliados:", len(medias))
    print(f"Soma das médias: {soma_medias:.2f}")
    print(f"Média geral por recursividade: {media_geral:.2f}")


def gerar_relatorio_consolidado():  # FUNÇÃO: Relatório final consolidado
    print("\n===== RELATÓRIO CONSOLIDADO =====")

    total_estudantes = len(estudantes)
    avaliacoes_completas = 0
    avaliacoes_pendentes = 0

    aprovados = 0
    recuperacao = 0
    reprovados = 0

    # Dicionário para agrupar as médias por turma
    medias_turmas = {}

    # Lista auxiliar para armazenar as médias dos estudantes avaliados
    medias_estudantes = []

    # Lista auxiliar para identificar as turmas cadastradas
    turmas = []

    for estudante in estudantes:

        nome_turma = estudante["turma"]

        # Verifica se a turma já foi contabilizada
        if nome_turma.lower() not in [
            turma.lower() for turma in turmas
        ]:
            turmas.append(nome_turma)

        if None not in estudante["notas"]:
            avaliacoes_completas += 1

            media = calcular_media(estudante["notas"])
            situacao = classificar_situacao(media)

            medias_estudantes.append({
                "nome": estudante["nome"],
                "media": media
            })

            if situacao == "APROVADO":
                aprovados += 1
            elif situacao == "RECUPERAÇÃO":
                recuperacao += 1
            else:
                reprovados += 1

            # Agrupa as médias dos estudantes de cada turma
            chave_turma = nome_turma.lower()

            if chave_turma not in medias_turmas:
                medias_turmas[chave_turma] = {
                    "nome": nome_turma,
                    "medias": []
                }

            medias_turmas[chave_turma]["medias"].append(media)

        else:
            avaliacoes_pendentes += 1

    print("\n============================================")
    print("       RELATÓRIO DA INSTITUIÇÃO")
    print("============================================")

    print("Quantidade de turmas cadastradas:", len(turmas))
    print("Quantidade total de estudantes:", total_estudantes)
    print("Avaliações completas:", avaliacoes_completas)
    print("Avaliações pendentes:", avaliacoes_pendentes)

    print("\n===== SITUAÇÃO ACADÊMICA =====")
    print("Aprovados:", aprovados)
    print("Em recuperação:", recuperacao)
    print("Reprovados:", reprovados)

    if avaliacoes_completas > 0:

        # Calcula a média geral da instituição
        soma_medias = 0

        for estudante in medias_estudantes:
            soma_medias += estudante["media"]

        media_instituicao = soma_medias / avaliacoes_completas

        print(f"\nMédia geral da instituição: {media_instituicao:.2f}")

        # Ordena uma cópia para identificar maior e menor média
        estudantes_ordenados = sorted(
            medias_estudantes,
            key=lambda estudante: (
                -estudante["media"],
                estudante["nome"].casefold()
            )
        )

        maior_media = estudantes_ordenados[0]
        menor_media = sorted(
            medias_estudantes,
            key=lambda estudante: (
                estudante["media"],
                estudante["nome"].casefold()
            )
        )[0]

        print("\n===== DESTAQUES ACADÊMICOS =====")
        print(
            "Maior média:",
            maior_media["nome"],
            "-",
            f"{maior_media['media']:.2f}"
        )

        print(
            "Menor média:",
            menor_media["nome"],
            "-",
            f"{menor_media['media']:.2f}"
        )

        # Calcula a média de cada turma que possui estudantes avaliados
        medias_gerais_turmas = []

        for chave_turma in medias_turmas:
            dados_turma = medias_turmas[chave_turma]

            soma_turma = sum(dados_turma["medias"])
            quantidade_turma = len(dados_turma["medias"])

            media_turma = soma_turma / quantidade_turma

            medias_gerais_turmas.append({
                "nome": dados_turma["nome"],
                "media": media_turma
            })

        # Ordena as turmas pela maior média e depois alfabeticamente
        medias_gerais_turmas.sort(
            key=lambda turma: (
                -turma["media"],
                turma["nome"].casefold()
            )
        )

        maior_turma = medias_gerais_turmas[0]

        print("\n===== DESTAQUE ENTRE TURMAS =====")
        print(
            "Turma com maior média geral:",
            maior_turma["nome"],
            "-",
            f"{maior_turma['media']:.2f}"
        )

    else:
        print("\nMédia geral da instituição: Não disponível.")
        print("Não existem estudantes com avaliações completas.")
        print("Maior e menor média: Não disponíveis.")
        print("Turma com maior média geral: Não disponível.")

    print("============================================")


def main():  # FUNÇÃO PRINCIPAL: Controlar a execução do sistema
    while True:
        exibir_menu()

        opcao = input("Informe a opção desejada: ").strip()

        match opcao:
            case "1":
                cadastrar_estudante()

            case "2":
                listar_estudantes()

            case "3":
                registrar_notas()

            case "4":
                consultar_desempenho()

            case "5":
                resumo_turma()

            case "6":
                alterar_cadastro()

            case "7":
                excluir_estudante()

            case "8":
                visualizar_matriz()

            case "9":
                consultar_analise_estatistica()

            case "10":
                consultar_ranking()

            case "11":
                realizar_busca_recursiva()

            case "12":
                consultar_media_recursividade()

            case "13":
                gerar_relatorio_consolidado()

            case "0":
                print("\nEncerrando o sistema...")
                print("Obrigado por utilizar o SIGA-Python!")
                break

            case _:
                print("\nOpção inválida!")


# ============================================================
# INÍCIO DA APLICAÇÃO
# ============================================================

main()
