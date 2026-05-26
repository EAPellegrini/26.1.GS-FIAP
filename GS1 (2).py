# =========================================
# GLOBAL SOLUTION - DATA DRIVEN APPLICATION
# Monitoramento Ambiental por Satélite
# =========================================

# Listas para armazenamento dos dados
tipos_eventos = []
paises = []
regioes = []
cidades = []

areas_afetadas = []
intensidades = []
ocorrencias = []

# =========================================
# VALIDAÇÃO QUANTIDADE DE EVENTOS
# =========================================

while True:

    entrada = input("Insira a quantidade de eventos: ").strip()

    # Verifica se está vazio
    if entrada == "":
        print("O campo não pode ficar vazio.")
        continue

    # Verifica se é número
    if not entrada.isdigit():
        print("Digite apenas números inteiros.")
        continue

    quantidade_eventos = int(entrada)

    if quantidade_eventos <= 0:
        print("Digite um número maior que zero.")
    else:
        break

# =========================================
# ENTRADA DOS EVENTOS
# =========================================

for i in range(quantidade_eventos):

    print(f"\n--- Evento {i + 1} ---")

    # =========================
    # Tipo do evento
    # =========================

    while True:
        tipo = input("Tipo do evento: ").strip()

        if tipo == "":
            print("O campo não pode ficar vazio.")
        else:
            break

    # =========================
    # País
    # =========================

    while True:
        pais = input("País: ").strip()

        if pais == "":
            print("O campo não pode ficar vazio.")
        else:
            break

    # =========================
    # Região
    # =========================

    while True:
        regiao = input("Região: ").strip()

        if regiao == "":
            print("O campo não pode ficar vazio.")
        else:
            break

    # =========================
    # Cidade
    # =========================

    while True:
        cidade = input("Cidade: ").strip()

        if cidade == "":
            print("O campo não pode ficar vazio.")
        else:
            break

    # =========================
    # Área afetada
    # =========================

    while True:

        entrada_area = input("Área afetada (km²): ").strip()

        if entrada_area == "":
            print("O campo não pode ficar vazio.")
            continue

        try:
            area = float(entrada_area)

            if area <= 0:
                print("A área deve ser maior que zero.")
            else:
                break

        except:
            print("Digite apenas números.")

    # =========================
    # Intensidade
    # =========================

    while True:

        entrada_intensidade = input("Intensidade (1 a 10): ").strip()

        if entrada_intensidade == "":
            print("O campo não pode ficar vazio.")
            continue

        if not entrada_intensidade.isdigit():
            print("Digite apenas números inteiros.")
            continue

        intensidade = int(entrada_intensidade)

        if intensidade < 1 or intensidade > 10:
            print("A intensidade deve estar entre 1 e 10.")
        else:
            break

    # =========================
    # Ocorrências
    # =========================

    while True:

        entrada_ocorrencia = input("Número de ocorrências: ").strip()

        if entrada_ocorrencia == "":
            print("O campo não pode ficar vazio.")
            continue

        if not entrada_ocorrencia.isdigit():
            print("Digite apenas números inteiros.")
            continue

        ocorrencia = int(entrada_ocorrencia)

        if ocorrencia < 0:
            print("Digite um valor válido.")
        else:
            break

    # =========================================
    # ARMAZENAMENTO DOS DADOS
    # =========================================

    tipos_eventos.append(tipo)
    paises.append(pais)
    regioes.append(regiao)
    cidades.append(cidade)

    areas_afetadas.append(area)
    intensidades.append(intensidade)
    ocorrencias.append(ocorrencia)

# =========================================
# ANÁLISE DOS DADOS
# =========================================

total_eventos = len(tipos_eventos)

area_total = sum(areas_afetadas)

media_intensidade = sum(intensidades) / total_eventos

# Evento com maior área
maior_area = max(areas_afetadas)
indice_maior_area = areas_afetadas.index(maior_area)

# Região com maior ocorrência
maior_ocorrencia = max(ocorrencias)
indice_ocorrencia = ocorrencias.index(maior_ocorrencia)

regiao_critica = regioes[indice_ocorrencia]

# Densidade média
densidade_media = sum(ocorrencias) / area_total

# Eventos acima da média
acima_media = 0

for intensidade in intensidades:
    if intensidade > media_intensidade:
        acima_media += 1

# =========================================
# EVENTO MAIS CRÍTICO
# =========================================

criticidade = []

for i in range(total_eventos):

    valor_criticidade = (
        intensidades[i] +
        areas_afetadas[i]
    )

    criticidade.append(valor_criticidade)

indice_critico = criticidade.index(max(criticidade))

# =========================================
# RELATÓRIO FINAL
# =========================================

print("\n")
print("=" * 40)
print(" RELATÓRIO DE ANÁLISE ")
print("=" * 40)

print(f"Total de eventos registrados: {total_eventos}")

print("-" * 40)
print("Resumo Geral")
print("-" * 40)

print(f"Área total afetada: {area_total:.2f} km²")

print(f"Média de intensidade: {media_intensidade:.2f}")

print("-" * 40)
print("Análises")
print("-" * 40)

print(f"Região com maior número de ocorrências: {regiao_critica}")

print(f"Quantidade de eventos acima da média: {acima_media}")

print(
    f"Densidade média de ocorrências: "
    f"{densidade_media:.2f} ocorrências/km²"
)

print("-" * 40)
print("Evento Mais Crítico")
print("-" * 40)

print(f"Tipo: {tipos_eventos[indice_critico]}")

print(
    f"Local: "
    f"{cidades[indice_critico]}, "
    f"{regioes[indice_critico]}, "
    f"{paises[indice_critico]}"
)

print(f"Intensidade: {intensidades[indice_critico]}")

print(
    f"Área afetada: "
    f"{areas_afetadas[indice_critico]:.2f} km²"
)

print("=" * 40)

# =========================================
# MAIOR ÁREA REGISTRADA
# =========================================

print("\nMaior área afetada registrada:")

print(f"Tipo: {tipos_eventos[indice_maior_area]}")

print(f"Cidade: {cidades[indice_maior_area]}")

print(
    f"Área: "
    f"{areas_afetadas[indice_maior_area]:.2f} km²"
)