# Pipeline de Dados IoT com Docker, PostgreSQL e Streamlit

## Visão Geral

Este projeto implementa um **pipeline completo de dados IoT**, responsável por coletar, processar, armazenar e visualizar leituras de temperatura provenientes de dispositivos sensores.

A solução integra tecnologias modernas como **Python, Docker, PostgreSQL e Streamlit**, simulando um cenário real de engenharia de dados aplicado à Internet das Coisas (IoT).

---

## Arquitetura do Projeto

O pipeline segue as seguintes etapas:

1. **Ingestão de Dados**

   * Leitura de dados CSV contendo medições de temperatura de dispositivos IoT

2. **Transformação**

   * Limpeza e padronização dos dados
   * Conversão de tipos
   * Tratamento de valores inválidos

3. **Armazenamento**

   * Inserção dos dados em um banco PostgreSQL via SQLAlchemy

4. **Modelagem**

   * Criação de views SQL para análise

5. **Visualização**

   * Dashboard interativo com Streamlit

---

## Estrutura do Projeto

```
projeto-iot-pipeline/
│
├── data/               # Base de dados (CSV)
├── src/                # Código fonte do pipeline
├── sql/                # Scripts SQL (tabelas e views)
├── docs/               # Documentação adicional
├── notebooks/          # Análise exploratória
├── docker-compose.yml  # Configuração do banco PostgreSQL
├── README.md           # Documentação principal
```

---

## Tecnologias Utilizadas

* Python
* Pandas
* SQLAlchemy
* PostgreSQL
* Docker / Docker Compose
* Streamlit
* Plotly

---

## Views SQL (Explicação Detalhada)

### 1. Média de Temperatura por Dispositivo

```sql
CREATE VIEW avg_temp_por_dispositivo AS
SELECT device_id, AVG(temperature) AS avg_temp
FROM temperature_readings
GROUP BY device_id;
```

**Objetivo:**

* Identificar o comportamento médio de cada sensor

**Uso:**

* Detectar dispositivos com comportamento anormal
* Comparar eficiência entre sensores

---

### 2. Leituras por Hora do Dia

```sql
CREATE VIEW leituras_por_hora AS
SELECT EXTRACT(HOUR FROM timestamp) AS hora, COUNT(*) AS contagem
FROM temperature_readings
GROUP BY hora;
```

**Objetivo:**

* Analisar a frequência de coleta ao longo do dia

**Uso:**

* Identificar horários de maior atividade
* Detectar possíveis falhas de coleta

---

### 3. Temperaturas Máximas e Mínimas por Dia

```sql
CREATE VIEW temp_max_min_por_dia AS
SELECT DATE(timestamp) AS data,
       MAX(temperature) AS temp_max,
       MIN(temperature) AS temp_min
FROM temperature_readings
GROUP BY data;
```

**Objetivo:**

* Avaliar variações térmicas diárias

**Uso:**

* Monitoramento de extremos
* Prevenção de falhas em ambientes sensíveis

---

## Insights Obtidos

A análise dos dados permitiu identificar padrões relevantes:

### 1. Padrões de Temperatura

* Dispositivos apresentam variações consistentes ao longo do dia
* Alguns sensores operam com média superior aos demais → possível falha ou ambiente diferente

---

### 2. Horários Críticos

* Pico de leituras em horários comerciais (ex: 08h–18h)
* Redução significativa à noite → possível economia de energia ou desligamento de sensores

---

### 3. Detecção de Anomalias

* Outliers de temperatura indicam:

  * Falhas de sensores
  * Mudanças abruptas no ambiente
  * Problemas operacionais

---

### 4. Tendência Diária

* Diferença entre temperaturas máximas e mínimas revela estabilidade térmica
* Grandes variações podem indicar ambientes não controlados

---

## Aplicações Reais

Este tipo de pipeline pode ser aplicado em diversos cenários:

### Indústria

* Monitoramento de máquinas para evitar superaquecimento
* Manutenção preditiva baseada em temperatura

---

### Saúde

* Controle de temperatura em armazenamento de vacinas
* Monitoramento de ambientes hospitalares

---

### Agricultura

* Monitoramento climático para plantações
* Otimização de irrigação e estufas

---

### Smart Buildings

* Controle de climatização
* Redução de consumo energético

---

## Como Executar o Projeto

### 1. Subir o banco de dados

```bash
docker-compose up -d
```

---

### 2. Criar ambiente virtual e instalar dependências

```bash
pip install -r requirements.txt
```

---

### 3. Executar o pipeline

```bash
python src/pipeline.py
```

---

### 4. Executar o dashboard

```bash
streamlit run src/dashboard.py
```

---

## Comandos Git Utilizados

```bash
# Inicializar repositório
git init

# Adicionar arquivos
git add .

# Criar commit
git commit -m "Projeto inicial: Pipeline de Dados IoT"

# Conectar ao repositório remoto
git remote add origin <URL_DO_REPOSITORIO>

# Enviar para o GitHub
git push -u origin main

# Atualizar repositório
git pull origin main
```

---

## Dashboard

Imagens presentes no diretório: docs/imagens
E também presentes no relatório teórico

---

## Link GitHub

https://github.com/alves-jean/IoT_BigData_IA.git

---

## Link YouTube

https://youtu.be/zMwTM63Wtgk

---

## Conclusão

Este projeto demonstra, na prática, a construção de um pipeline de dados moderno aplicado à IoT, integrando coleta, processamento, armazenamento e visualização.

Além de atender aos requisitos técnicos, a solução evidencia como dados podem gerar valor estratégico em diferentes áreas.

---
