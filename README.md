# Dashboard de Vendas com Python

Projeto de portfólio de **Rafael Pimentel** — Analista de Sistemas (Inovação) e professor de tecnologia.
A ideia é a mesma que uso em Power BI: transformar uma base de vendas bruta nos KPIs que um gestor olha primeiro, sem depender de planilha manual.

> Os dados são **100% sintéticos**, gerados pelo próprio script. Nenhum dado real de empresa ou cliente é usado.

## O que ele calcula

- Receita total, lucro bruto e margem
- Número de pedidos e ticket médio
- Receita e lucro por mês (com sazonalidade de fim de ano)
- Receita por categoria e participação por canal de venda

## Resultado da base de exemplo

| KPI | Valor |
|---|---|
| Receita total | R$ 3.081.115,70 |
| Lucro bruto | R$ 1.023.700,64 (margem de 33,2%) |
| Pedidos | 5.035 |
| Ticket médio | R$ 611,94 |

![Receita e lucro por mês](assets/receita_mensal.png)

![Receita por categoria e participação por canal](assets/categoria_e_canal.png)

## Como rodar

```bash
pip install -r requirements.txt
python src/gerar_dashboard.py
```

O script gera `data/vendas_sinteticas.csv`, imprime os KPIs no terminal e salva os gráficos em `assets/`.

## Estrutura

```
dashboard-vendas-python/
├── src/gerar_dashboard.py   # gera a base, calcula KPIs e plota os gráficos
├── data/                    # CSV sintético gerado
├── assets/                  # gráficos do dashboard
└── requirements.txt
```

## Tecnologias

Python · pandas · NumPy · Matplotlib

No dia a dia também trabalho com Power BI, SQL Server, Oracle, PostgreSQL, Excel/VBA e JavaScript/TypeScript.

---

Rafael Pimentel · Belo Horizonte e região, Brasil
LinkedIn: https://www.linkedin.com/in/rafael-pimentel-0b679513a
