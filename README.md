# Pipeline ETL Batch - E-commerce Sintético

Este projeto implementa um pipeline ETL (Extract, Transform, Load) em lote para simular o processamento de dados de um e-commerce.

## Estrutura do Projeto

- `data/raw/`: Contém os arquivos CSV originais gerados sinteticamente.
- `data/processed/`: Reservado para dados transformados (se necessário exportar).
- `data/ecommerce_analytics.duckdb`: Banco de dados analítico local.
- `scripts/generate_data.py`: Script para geração de dados fake usando a biblioteca Faker.
- `scripts/etl_pipeline.py`: Script principal do pipeline ETL.
- `scripts/analytics_queries.py`: Script para execução das consultas analíticas.
- `logs/`: Registros de execução do pipeline e resultados das consultas.

## Como Executar

1. **Geração de Dados**:
   ```bash
   python3 scripts/generate_data.py
   ```

2. **Execução do Pipeline**:
   ```bash
   python3 scripts/etl_pipeline.py
   ```

3. **Consultas Analíticas**:
   ```bash
   python3 scripts/analytics_queries.py
   ```

## Requisitos Atendidos

- Geração de dados com Faker (3.000 clientes, 300 produtos, 10.000 pedidos, 20.000 itens).
- Transformações: ajuste de tipos, tratamento de nulos, cálculo de valor total, joins e consolidação.
- Carga em DuckDB com tabelas brutas, tratadas e analíticas.
- Respostas para faturamento mensal, por categoria, pedidos por estado, ticket médio e top produtos.
- Implementação de logs e idempotência (CREATE OR REPLACE).
