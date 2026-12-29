"""Dashboard de vendas com Python — projeto de portfólio de Rafael Pimentel.

Gera uma base de vendas sintética (nenhum dado real de empresa ou cliente),
calcula os KPIs que um gestor olha primeiro e salva os gráficos em assets/.

Uso:
    pip install -r requirements.txt
    python src/gerar_dashboard.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(42)

# ---------------------------------------------------------------- base sintética
meses = pd.period_range("2026-01", periods=12, freq="M")
categorias = ["Eletrônicos", "Casa e cozinha", "Beleza", "Esporte", "Papelaria"]
canais = ["Loja física", "E-commerce", "Marketplace"]
regioes = ["Sudeste", "Sul", "Nordeste", "Centro-Oeste", "Norte"]

linhas = []
for mes in meses:
    # sazonalidade simples: pico em novembro/dezembro, vale em fevereiro
    fator = 1.0 + 0.35 * np.cos((mes.month - 11) / 12 * 2 * np.pi)
    for _ in range(int(420 * fator)):
        categoria = rng.choice(categorias, p=[0.30, 0.24, 0.18, 0.16, 0.12])
        preco_base = {"Eletrônicos": 480, "Casa e cozinha": 190, "Beleza": 95,
                      "Esporte": 220, "Papelaria": 45}[categoria]
        quantidade = int(rng.integers(1, 5))
        preco = round(float(rng.normal(preco_base, preco_base * 0.25)), 2)
        custo = round(preco * float(rng.uniform(0.55, 0.78)), 2)
        linhas.append({
            "data": f"{mes}-15",
            "categoria": categoria,
            "canal": rng.choice(canais, p=[0.42, 0.36, 0.22]),
            "regiao": rng.choice(regioes, p=[0.48, 0.19, 0.17, 0.10, 0.06]),
            "quantidade": quantidade,
            "receita": round(preco * quantidade, 2),
            "custo": round(custo * quantidade, 2),
        })

df = pd.DataFrame(linhas)
df["data"] = pd.to_datetime(df["data"])
df["lucro"] = df["receita"] - df["custo"]
df.to_csv(RAIZ / "data" / "vendas_sinteticas.csv", index=False)

# ---------------------------------------------------------------- KPIs
receita = df["receita"].sum()
lucro = df["lucro"].sum()
pedidos = len(df)
ticket = receita / pedidos
margem = lucro / receita * 100

mensal = df.groupby(df["data"].dt.to_period("M"))[["receita", "lucro"]].sum()
por_categoria = df.groupby("categoria")["receita"].sum().sort_values()
por_canal = df.groupby("canal")["receita"].sum()

print(f"Receita total : R$ {receita:,.2f}")
print(f"Lucro bruto   : R$ {lucro:,.2f}  (margem {margem:.1f}%)")
print(f"Pedidos       : {pedidos:,}")
print(f"Ticket médio  : R$ {ticket:,.2f}")

# ---------------------------------------------------------------- gráficos
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.titlesize": 13,
                     "axes.labelsize": 10, "figure.facecolor": "white"})
AZUL, VERDE, CINZA = "#1f4e79", "#2e9e6b", "#8a8f98"

fig, ax = plt.subplots(figsize=(10, 4.2))
rotulos = [str(p) for p in mensal.index]
ax.plot(rotulos, mensal["receita"] / 1000, marker="o", color=AZUL, linewidth=2.5, label="Receita")
ax.fill_between(rotulos, mensal["receita"] / 1000, alpha=0.12, color=AZUL)
ax.plot(rotulos, mensal["lucro"] / 1000, marker="s", color=VERDE, linewidth=2, label="Lucro bruto")
ax.set_title("Receita e lucro bruto por mês (R$ mil) — dados sintéticos")
ax.tick_params(axis="x", rotation=45)
ax.grid(axis="y", alpha=0.3)
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(RAIZ / "assets" / "receita_mensal.png", dpi=160)
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
axes[0].barh(por_categoria.index, por_categoria.values / 1000, color=AZUL)
axes[0].set_title("Receita por categoria (R$ mil)")
axes[0].grid(axis="x", alpha=0.3)
axes[1].pie(por_canal.values, labels=por_canal.index, autopct="%1.0f%%",
            colors=[AZUL, VERDE, CINZA], startangle=90,
            wedgeprops={"width": 0.45, "edgecolor": "white"})
axes[1].set_title("Participação por canal")
fig.tight_layout()
fig.savefig(RAIZ / "assets" / "categoria_e_canal.png", dpi=160)
plt.close(fig)

print("Gráficos salvos em assets/ e base em data/vendas_sinteticas.csv")
