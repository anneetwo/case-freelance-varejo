# 🧾 Case Freelance: Empório Raiz

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Status](https://img.shields.io/badge/entrega-relatório%20executivo-2ea44f)

Estudo de caso que mostra **como eu conduzo um projeto freelance de dados**, do primeiro contato com o cliente até a entrega de recomendações práticas.

> ℹ️ O **Empório Raiz** é um cliente fictício: um empório de produtos naturais com loja física, WhatsApp e iFood. Os dados são **simulados** (`src/gerar_dados.py`) para preservar a confidencialidade que dou aos dados de clientes reais, mas reproduzem padrões comuns no varejo: sazonalidade, concentração de vendas e estoque mal dimensionado.

📄 **[Leia o relatório executivo entregue ao cliente](relatorio/relatorio_executivo.md)**

---

## 1. O pedido do cliente

> *"A gente vende bem, mas no fim do mês o caixa está sempre apertado. Não sabemos o que comprar, o que tirar da prateleira nem onde focar."*

O empório tinha dois anos de vendas no sistema do caixa, exportados em planilhas, mas nunca tinha olhado para esses dados.

## 2. Diagnóstico: as perguntas que combinamos responder

1. O negócio está crescendo? De onde vem o crescimento?
2. Quais produtos realmente sustentam o faturamento?
3. Tem dinheiro parado em estoque? Quanto?
4. Em que dias e horários a loja mais vende?
5. Qual canal (loja, WhatsApp, iFood) vale mais a pena?
6. Quem são os melhores clientes?

## 3. O que eu entreguei

| Entregável | Arquivo |
|---|---|
| Relatório executivo com 5 achados e plano de ação priorizado | [`relatorio/relatorio_executivo.md`](relatorio/relatorio_executivo.md) |
| Lista de produtos com estoque parado, pronta para ação | [`relatorio/estoque_parado.csv`](relatorio/estoque_parado.csv) |
| Gráficos para a reunião de apresentação | [`relatorio/graficos/`](relatorio/graficos/) |
| Código reprodutível para refazer a análise todo mês | [`src/analise.py`](src/analise.py) |

## 4. Principais achados

| Achado | Recomendação |
|---|---|
| **+13% de receita em 2024**, mas ticket médio parado em ~R$ 120 | Kits e venda cruzada para aumentar o ticket |
| **22 produtos (21%) = 80% da receita** | Alerta de reposição para não faltar |
| **~R$ 53 mil parados** em 33 produtos com mais de 4 meses de estoque | Promoção para girar e congelar compras |
| **WhatsApp: ticket de R$ 186**, 73% maior que na loja | Estruturar o atendimento do canal |
| **20% dos clientes = 71% da receita** identificada | Programa simples de fidelidade |
| **Dezembro +48%, janeiro −26%** em relação à média | Compras sazonais planejadas |

![Curva ABC](relatorio/graficos/02_curva_abc.png)

---

## 💼 Como eu trabalho

```mermaid
flowchart LR
    A[1. Conversa inicial<br/>gratuita] --> B[2. Diagnóstico<br/>dos dados]
    B --> C[3. Proposta<br/>escopo, prazo e valor]
    C --> D[4. Análise<br/>e entregas parciais]
    D --> E[5. Apresentação<br/>e plano de ação]
    E --> F[6. Acompanhamento<br/>opcional]
```

- **Linguagem de negócio:** o relatório é escrito para o dono da empresa, não para outro analista.
- **Entregas parciais:** o cliente vê resultados ao longo do projeto, não só no final.
- **Confidencialidade:** os dados do cliente não saem do ambiente combinado e não são publicados.
- **Reprodutível:** o código fica com o cliente e pode ser rodado de novo todo mês.

📫 Quer algo parecido para o seu negócio? Fale comigo pelo [meu perfil](https://github.com/anneetwo).

---

## ▶️ Como reproduzir

```bash
pip install -r requirements.txt
python src/gerar_dados.py   # gera os dados simulados em data/
python src/analise.py       # gera gráficos e indicadores em relatorio/
```

## 📁 Estrutura

```
├── data/                  # dados simulados do cliente
├── src/
│   ├── gerar_dados.py     # simulação dos dados
│   └── analise.py         # análise, gráficos e indicadores
└── relatorio/
    ├── relatorio_executivo.md
    ├── estoque_parado.csv
    ├── indicadores.md
    └── graficos/
```

---

Feito por **Anne** · [GitHub](https://github.com/anneetwo)
