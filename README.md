# 📊 CarPoint - Análise de Incidentes

🚀 Projeto acadêmico de análise exploratória de dados com foco em incidentes operacionais.

---

## 📌 Contexto

A CarPoint é uma plataforma digital de financiamento automotivo que opera através de três canais principais:

- 📱 App Mobile  
- 🌐 Web  
- 🔗 API para parceiros  

Este projeto simula um cenário fictício de incidentes técnicos ocorridos ao longo de um mês, com o objetivo de estruturar dados e realizar análise exploratória inicial.

---

## 🎯 Objetivo

Analisar os incidentes técnicos para:

- Monitorar o volume de incidentes
- Avaliar o cumprimento de SLA
- Identificar canais mais impactados
- Medir o impacto em clientes
- Explorar indicadores operacionais básicos

---

## 📂 Estrutura de Dados

A base de dados contém as seguintes colunas:

- `id_incidente`
- `data_abertura`
- `data_encerramento`
- `canal`
- `tipo_incidente`
- `prioridade`
- `clientes_afetados`
- `sla_horas`
- `tempo_resolucao_horas`

Os dados foram gerados de forma fictícia utilizando Python para simular um ambiente realista de operação.

---

## 📈 KPIs Analisados

1. 📊 Volume total de incidentes  
2. ⏱ Tempo médio de resolução  
3. ✅ Percentual de SLA cumprido  
4. 📱 Incidentes por canal  
5. 👥 Total de clientes afetados  

---

## 📊 Resultados Obtidos

- **Volume total:** 50 incidentes  
- **Tempo médio de resolução:** 3.87 horas  
- **SLA cumprido:** 56%  
- **Total de clientes impactados:** 39.610  

### Distribuição por canal:

- App Mobile: 19  
- API Parceiros: 16  
- Web: 15  

---

## 🔎 Interpretação

A análise indica que apenas 56% dos incidentes foram resolvidos dentro do SLA estabelecido, evidenciando uma oportunidade clara de melhoria operacional.

O canal App Mobile apresentou o maior volume de incidentes, o que pode indicar maior utilização da plataforma ou possíveis fragilidades técnicas nesse canal.

O impacto total ultrapassou 39 mil clientes, reforçando a importância de monitoramento contínuo e melhoria dos processos de resposta.

---

## 🛠 Tecnologias Utilizadas

- Python  
- Pandas  
- NumPy  
- Git & GitHub  

---

## 👩‍💻 Autor

Projeto desenvolvido para fins acadêmicos e prática em estruturação e análise de dados.
