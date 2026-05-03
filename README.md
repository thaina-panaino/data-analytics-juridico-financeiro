# Data Analytics: Faturamento Extrajudicial Brasileiro

## Sobre o Projeto:

Este projeto analisa o comportamento financeiro das serventias extrajudiciais (cartórios) no Brasil. Utilizando dados abertos do **Conselho Nacional de Justiça (CNJ)**, a aplicação processa um histórico de arrecadação para identificar tendências de crescimento, volume de unidades ativas e o impacto financeiro total no ecossistema judiciário.

O dataset principal conta com mais de 470.000 registros, exigindo uma abordagem otimizada para tratamento de dados e performance.

## Tecnologias e Ferramentas

    Linguagem: Python 3.12

    Processamento de Dados: Pandas

    Leitura de Arquivos: Openpyxl (motor .xlsx)

    Visualização: Matplotlib

    Ambiente: Jupyter Notebook (.ipynb) e Scripts (.py) isolados em ambiente virtual (.venv)

## Resultados e KPIs

Após o processamento da esteira de dados, os seguintes indicadores foram extraídos:

    Faturamento Total Acumulado: +R$ 302 Bilhões

    Volume de Dados: ~474.000 linhas processadas

    Rede Analisada: +12.000 serventias únicas (CNS)

    Tendência: Crescimento exponencial identificado a partir de 2020, com pico em 2024

## Estrutura do Pipeline
Extração e Limpeza

Os dados brutos passam por um processo de normalização para garantir que datas e valores monetários sejam interpretados corretamente pelo Python.

## Análise Exploratória
Identificação do número de cartórios únicos e soma global da arrecadação para validar a integridade da base.

![Exploração de Dados](imagens/analista.png)

## Visualização de Dados
Geração de gráficos de barras para representar a evolução temporal do faturamento.

![Evolução Anual](imagens/grafico_faturamento.png)
