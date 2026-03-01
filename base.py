import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# define uma semente para que os números aleatórios sejam sempre os mesmos
np.random.seed(42)

# listas com valores possíveis para os campos categóricos
canais = ["App Mobile", "Web", "API Parceiros"]
tipos = ["Erro Login", "Lentidão", "Erro Simulação", "Falha Pagamento"]
prioridades = ["Alta", "Média", "Baixa"]

# lista vazia para armazenar os registros
dados = []

# loop para criar 50 incidentes fictícios
for i in range(1, 51):
    abertura = datetime(2026, 2, random.randint(1, 28), random.randint(8, 20))  # gera uma data aleatória de abertura em fevereiro de 2026, dos dias 1 até 28, das 8h às 20h
    tempo_resolucao = round(random.uniform(0.5, 8), 2)  # gera um tempo de resolução aleatório entre 0.5 e 8 horas
    encerramento = abertura + timedelta(hours=tempo_resolucao)  # define a data de encerramento somando o tempo de resolução à data de abertura
    sla = random.choice([2, 4, 6])  # define um SLA aleatório (2h, 4h ou 6h)

    # adiciona uma linha na lista de dados
    dados.append([
        i,                              # ID do incidente
        abertura,                       # data de abertura
        encerramento,                   # data de encerramento
        random.choice(canais),          # canal aleatório
        random.choice(tipos),           # tipo de incidente aleatório
        random.choice(prioridades),     # prioridade aleatória
        random.randint(10, 1500),       # número de clientes afetados
        sla,                            # SLA definido
        tempo_resolucao                 # tempo real de resolução
    ])

# cria o DataFrame a partir da lista de dados
df = pd.DataFrame(dados, columns=[
    "id_incidente",
    "data_abertura",
    "data_encerramento",
    "canal",
    "tipo_incidente",
    "prioridade",
    "clientes_afetados",
    "sla_horas",
    "tempo_resolucao_horas"
])

# salva o DataFrame como arquivo CSV
df.to_csv("incidentes_carpoint.csv", index=False)

# mostra as primeiras 5 linhas da base
print(df.head())

# EXPLORAÇÃO INICIAL / CÁLCULO DE KPIs

print("\n--- ANÁLISE DE KPIs ---\n")

# KPI 1 - volume total de incidentes
# len(df) conta quantas linhas existem no DataFrame
print("Volume total de incidentes:", len(df))


# KPI 2 - tempo médio de resolução
# .mean() calcula a média dessa coluna
# round(valor, 2) arredonda para 2 casas decimais
print("Tempo médio de resolução:",
      round(df["tempo_resolucao_horas"].mean(), 2), "horas")


# KPI 3 - SLA cumprido

# criando uma nova coluna chamada "sla_cumprido"
# comparando: df["tempo_resolucao_horas"] <= df["sla_horas"]
df["sla_cumprido"] = df["tempo_resolucao_horas"] <= df["sla_horas"]

# Como True vale 1 e False vale 0 em Python, podemos tirar a média dessa coluna booleana
percentual_sla = df["sla_cumprido"].mean() * 100
print("Percentual de SLA cumprido:",
      round(percentual_sla, 2), "%")


# KPI 4 - incidentes por canal
# .value_counts() conta quantas vezes cada valor aparece
print("\nIncidentes por canal:")
print(df["canal"].value_counts())


# KPI 5 - total de clientes afetados
# .sum() soma todos os valores da coluna
print("\nTotal de clientes afetados:",
      df["clientes_afetados"].sum())

print("\nAnálise concluída com sucesso.")