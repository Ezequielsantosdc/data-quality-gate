# Data Quality Gate

Ferramenta autoral de linha de comando para validar arquivos CSV antes de uma carga analítica. O projeto transforma regras de qualidade em um relatório objetivo, útil para pipelines de dados e governança operacional.

## Validações

- Colunas obrigatórias
- Linhas duplicadas
- Valores nulos
- Valores negativos em métricas selecionadas

## Executar

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python quality_gate.py sample_shipments.csv
pytest -q
```

Os arquivos de exemplo usam dados sintéticos.
