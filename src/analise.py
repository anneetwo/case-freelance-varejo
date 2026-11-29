"""Análise do Empório Raiz: gera os gráficos e os números do relatório.

Uso: python src/analise.py
Saídas: relatorio/graficos/*.png e relatorio/indicadores.md
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
GRAF = RAIZ / "relatorio" / "graficos"
AZUL, LARANJA, CINZA, TEXTO = "#257de0", "#f47230", "#b8b8b8", "#191919"

plt.rcParams.update({
    "figure.dpi": 130, "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#cccccc", "axes.labelcolor": TEXTO, "xtick.color": "#666666",
    "ytick.color": "#666666", "axes.grid": True, "grid.color": "#eeeeee", "axes.axisbelow": True,
    "axes.titleweight": "bold", "axes.titlelocation": "left",
})


def reais(v: float) -> str:
    return f"R$ {v:,.0f}".replace(",", ".")


def carregar() -> pd.DataFrame:
    vendas = pd.read_csv(RAIZ / "data" / "vendas.csv", parse_dates=["data"])
    prods = pd.read_csv(RAIZ / "data" / "produtos.csv")
    df = vendas.merge(prods, on="produto_id")
    df["receita"] = df["quantidade"] * df["preco_unitario"]
    df["lucro_bruto"] = df["quantidade"] * (df["preco_unitario"] - df["custo"])
    return df


def salvar(fig, nome):
    fig.tight_layout()
    fig.savefig(GRAF / nome, bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    GRAF.mkdir(parents=True, exist_ok=True)
    df = carregar()
    ind = {}

    # 1. Visão geral -------------------------------------------------------
    pedidos = df.groupby("pedido_id").agg(data=("data", "first"), receita=("receita", "sum"),
                                          cliente=("cliente_id", "first"), canal=("canal", "first"))
    for ano in (2023, 2024):
        p = pedidos[pedidos["data"].dt.year == ano]
        ind[f"receita_{ano}"] = p["receita"].sum()
        ind[f"pedidos_{ano}"] = len(p)
        ind[f"ticket_{ano}"] = p["receita"].mean()
    ind["crescimento"] = 100 * (ind["receita_2024"] / ind["receita_2023"] - 1)
    ind["margem_bruta"] = 100 * df["lucro_bruto"].sum() / df["receita"].sum()

    # 2. Receita mensal ----------------------------------------------------
    mensal = df.set_index("data")["receita"].resample("MS").sum()
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.plot(mensal.index, mensal.values / 1000, color=AZUL, lw=2, marker="o", ms=4)
    pico = mensal.idxmax()
    ax.annotate(f"Pico: {pico:%m/%Y}\n{reais(mensal.max())}", (pico, mensal.max() / 1000),
                xytext=(-110, -10), textcoords="offset points", color=TEXTO,
                arrowprops={"arrowstyle": "-", "color": "#999999"})
    ax.set_title("Receita mensal (R$ mil)")
    ax.set_ylim(bottom=0)
    salvar(fig, "01_receita_mensal.png")
    sazonal = mensal.groupby(mensal.index.month).mean()
    ind["dez_vs_media"] = 100 * (sazonal[12] / sazonal.mean() - 1)
    ind["jan_vs_media"] = 100 * (sazonal[1] / sazonal.mean() - 1)

    # 3. Curva ABC ---------------------------------------------------------
    abc = df.groupby(["produto_id", "produto", "categoria"])["receita"].sum().sort_values(ascending=False).reset_index()
    abc["acumulado"] = abc["receita"].cumsum() / abc["receita"].sum()
    abc["classe"] = pd.cut(abc["acumulado"], [0, 0.8, 0.95, 1.0001], labels=["A", "B", "C"])
    contagem = abc["classe"].value_counts().reindex(["A", "B", "C"])
    ind["abc"] = contagem.to_dict()
    ind["pct_produtos_A"] = 100 * contagem["A"] / len(abc)
    fig, ax = plt.subplots(figsize=(9, 3.6))
    cores = abc["classe"].map({"A": AZUL, "B": LARANJA, "C": CINZA})
    ax.bar(range(len(abc)), abc["receita"] / 1000, color=cores, width=0.8)
    ax.set_title("Curva ABC: receita por produto (R$ mil)")
    ax.set_xlabel("Produtos, do que mais vende ao que menos vende")
    ax.set_xticks([])
    for classe, cor in [("A", AZUL), ("B", LARANJA), ("C", CINZA)]:
        ax.bar(0, 0, color=cor, label=f"Classe {classe}: {contagem[classe]} produtos")
    ax.legend(frameon=False)
    salvar(fig, "02_curva_abc.png")

    # 4. Dia da semana x horário -------------------------------------------
    df["dia_semana"] = df["data"].dt.dayofweek
    dias = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
    por_dia = df.groupby("dia_semana")["receita"].sum() / df["data"].dt.to_period("W").nunique()
    fig, ax = plt.subplots(figsize=(6, 3.4))
    cor_dia = [LARANJA if d == por_dia.idxmax() else AZUL for d in por_dia.index]
    ax.bar(dias, por_dia.values, color=cor_dia, width=0.6)
    ax.set_title("Receita média por dia da semana (R$)")
    salvar(fig, "03_dia_semana.png")
    ind["sabado_vs_domingo"] = por_dia[5] / por_dia[6]
    ind["melhor_dia"] = dias[por_dia.idxmax()]
    ind["pior_dia"] = dias[por_dia.idxmin()]

    pedidos_hora = df.drop_duplicates("pedido_id").groupby("hora").size()
    ind["pct_pedidos_14_18"] = 100 * pedidos_hora.loc[14:17].sum() / pedidos_hora.sum()

    # 5. Clientes ----------------------------------------------------------
    ident = pedidos.dropna(subset=["cliente"])
    ind["pct_pedidos_identificados"] = 100 * len(ident) / len(pedidos)
    freq = ident.groupby("cliente")["receita"].agg(["count", "sum"]).sort_values("sum", ascending=False)
    top20 = freq.head(int(len(freq) * 0.2))
    ind["clientes"] = len(freq)
    ind["top20_pct_receita_identificada"] = 100 * top20["sum"].sum() / freq["sum"].sum()
    ind["pct_clientes_1_compra"] = 100 * (freq["count"] == 1).mean()

    # 6. Canais ------------------------------------------------------------
    canais = pedidos.groupby("canal")["receita"].agg(["sum", "mean", "count"])
    ind["canais"] = canais.round(2).to_dict("index")

    # 7. Estoque parado ----------------------------------------------------
    estoque = pd.read_csv(RAIZ / "data" / "estoque.csv")
    ultimos_90 = df[df["data"] >= df["data"].max() - pd.Timedelta(days=90)]
    giro = ultimos_90.groupby("produto_id")["quantidade"].sum() / 90
    estoque = estoque.merge(giro.rename("venda_dia"), on="produto_id", how="left").fillna({"venda_dia": 0})
    estoque = estoque.merge(pd.read_csv(RAIZ / "data" / "produtos.csv"), on="produto_id")
    estoque["dias_cobertura"] = estoque["estoque_atual"] / estoque["venda_dia"].replace(0, 0.01)
    parado = estoque[estoque["dias_cobertura"] > 120]
    ind["produtos_parados"] = len(parado)
    ind["capital_parado"] = (parado["estoque_atual"] * parado["custo"]).sum()
    parado.sort_values("dias_cobertura", ascending=False)[
        ["produto", "categoria", "estoque_atual", "venda_dia", "dias_cobertura"]
    ].round(1).to_csv(RAIZ / "relatorio" / "estoque_parado.csv", index=False)

    # 8. Margem por categoria ----------------------------------------------
    cat = df.groupby("categoria")[["receita", "lucro_bruto"]].sum()
    cat["margem_pct"] = 100 * cat["lucro_bruto"] / cat["receita"]
    cat = cat.sort_values("receita")
    fig, ax = plt.subplots(figsize=(8, 3.8))
    ax.barh(cat.index, cat["receita"] / 1000, color=AZUL, height=0.6)
    for i, (r, m) in enumerate(zip(cat["receita"], cat["margem_pct"])):
        ax.text(r / 1000 + 2, i, f"margem {m:.0f}%", va="center", color="#666666", fontsize=9)
    ax.set_title("Receita por categoria (R$ mil) e margem bruta")
    ax.grid(axis="y", visible=False)
    salvar(fig, "04_categorias.png")

    # Saída -----------------------------------------------------------------
    linhas = ["# Indicadores calculados", ""]
    for k, v in ind.items():
        linhas.append(f"- **{k}**: {round(v, 2) if isinstance(v, float) else v}")
    (RAIZ / "relatorio" / "indicadores.md").write_text("\n".join(linhas) + "\n")
    print("\n".join(linhas))
    print(cat.round(1))


if __name__ == "__main__":
    main()
