"""Gera os dados SIMULADOS do cliente fictício "Empório Raiz".

Clientes reais têm dados confidenciais, então este case usa uma base simulada
com comportamento realista: sazonalidade (dezembro forte, janeiro fraco),
picos no fim de semana, poucos produtos concentrando a receita e um grupo
de clientes fiéis que compra com frequência.

Uso: python src/gerar_dados.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(2024)

# categoria: (preço mínimo, preço máximo, nº de produtos, peso na demanda)
CATEGORIAS = {
    "Cafés e chás": (18, 55, 14, 1.4),
    "Grãos e cereais": (8, 30, 22, 1.6),
    "Castanhas e snacks": (10, 45, 18, 1.5),
    "Mel e geleias": (15, 40, 10, 0.8),
    "Queijos e frios": (22, 80, 12, 1.1),
    "Bebidas naturais": (7, 22, 14, 1.2),
    "Suplementos": (40, 140, 8, 0.35),
    "Utensílios": (25, 110, 6, 0.15),
}
SAZONALIDADE = {1: 0.78, 2: 0.82, 3: 0.92, 4: 0.95, 5: 1.05, 6: 0.98,
                7: 0.95, 8: 0.97, 9: 1.0, 10: 1.05, 11: 1.15, 12: 1.45}
DIA_SEMANA = [0.75, 0.85, 0.9, 0.95, 1.15, 1.45, 0.6]   # seg ... dom


def produtos() -> pd.DataFrame:
    linhas = []
    for categoria, (pmin, pmax, n, demanda) in CATEGORIAS.items():
        for i in range(n):
            preco = round(rng.uniform(pmin, pmax), 2)
            linhas.append({
                "produto_id": f"P{len(linhas) + 1:03d}",
                "produto": f"{categoria.split()[0]} {i + 1:02d}",
                "categoria": categoria,
                "preco": preco,
                "custo": round(preco * rng.uniform(0.45, 0.7), 2),
                "popularidade": (rng.pareto(1.2) + 0.1) * demanda,   # poucos produtos vendem muito
            })
    return pd.DataFrame(linhas)


def main() -> None:
    prods = produtos()
    peso = (prods["popularidade"] / prods["popularidade"].sum()).to_numpy()

    n_clientes = 1800
    fidelidade = rng.pareto(1.5, n_clientes) + 0.2
    prob_cliente = fidelidade / fidelidade.sum()

    dias = pd.date_range("2023-01-01", "2024-12-31", freq="D")
    vendas, item_id = [], 0
    for dia in dias:
        crescimento = 1 + 0.12 * (dia - dias[0]).days / 365
        media = 30 * SAZONALIDADE[dia.month] * DIA_SEMANA[dia.dayofweek] * crescimento
        for pedido in range(rng.poisson(media)):
            pedido_id = f"{dia:%Y%m%d}-{pedido:03d}"
            cliente = f"C{rng.choice(n_clientes, p=prob_cliente) + 1:04d}" if rng.random() < 0.62 else None
            hora = int(np.clip(rng.normal(15.5, 2.8), 8, 20))
            canal = rng.choice(["Loja", "WhatsApp", "iFood"], p=[0.68, 0.2, 0.12])
            # iFood: pedidos menores; WhatsApp: encomendas maiores
            n_itens = {"Loja": rng.integers(1, 4), "WhatsApp": rng.integers(2, 6), "iFood": rng.integers(1, 3)}[canal]
            for _ in range(n_itens):
                p = prods.iloc[rng.choice(len(prods), p=peso)]
                item_id += 1
                vendas.append({
                    "pedido_id": pedido_id, "data": dia.date(), "hora": hora, "canal": canal,
                    "cliente_id": cliente, "produto_id": p["produto_id"],
                    "quantidade": int(rng.choice([1, 1, 1, 2, 2, 3])), "preco_unitario": p["preco"],
                })

    vendas = pd.DataFrame(vendas)
    # Estoque atual: alguns produtos com excesso (compra mal planejada)
    estoque = prods[["produto_id"]].copy()
    estoque["estoque_atual"] = rng.integers(5, 60, len(prods))
    excesso = rng.choice(len(prods), 15, replace=False)
    estoque.loc[excesso, "estoque_atual"] = rng.integers(80, 200, 15)

    (RAIZ / "data").mkdir(exist_ok=True)
    prods.drop(columns="popularidade").to_csv(RAIZ / "data" / "produtos.csv", index=False)
    vendas.to_csv(RAIZ / "data" / "vendas.csv", index=False)
    estoque.to_csv(RAIZ / "data" / "estoque.csv", index=False)
    print(f"{len(vendas):,} itens vendidos em {vendas['pedido_id'].nunique():,} pedidos".replace(",", "."))


if __name__ == "__main__":
    main()
