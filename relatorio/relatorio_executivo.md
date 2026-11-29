# Relatório Executivo · Empório Raiz

**Período analisado:** jan/2023 a dez/2024 · **Entregue para:** sócios do Empório Raiz

> Cliente fictício com dados simulados, criado para demonstrar como conduzo um projeto freelance.

---

## Resumo em 30 segundos

1. **O negócio cresce (+13% em 2024), mas o crescimento vem de mais pedidos, não de ticket maior.** O ticket médio ficou estável em cerca de R$ 120.
2. **22 produtos (21% do catálogo) geram 80% da receita.** Eles não podem faltar na prateleira.
3. **Há cerca de R$ 53 mil parados em estoque** em 33 produtos que levariam mais de 4 meses para vender.
4. **O WhatsApp tem o maior ticket (R$ 186, contra R$ 108 na loja)** e já representa 31% da receita, mas é atendido sem processo.
5. **Dezembro vende 48% acima da média e janeiro 26% abaixo.** Hoje, a compra de estoque não acompanha essa sazonalidade.

---

## 1. Faturamento e sazonalidade

![Receita mensal](graficos/01_receita_mensal.png)

| Indicador | 2023 | 2024 | Variação |
|---|---|---|---|
| Receita | R$ 1,33 mi | R$ 1,50 mi | **+13,3%** |
| Pedidos | 10.997 | 12.548 | +14,1% |
| Ticket médio | R$ 120,76 | R$ 119,89 | −0,7% |
| Margem bruta | | 42,5% | |

**Recomendação:** antecipar a compra de estoque para novembro e criar uma ação de janeiro (kits pós-festas, assinatura de café) para suavizar a queda.

## 2. Quais produtos realmente importam (Curva ABC)

![Curva ABC](graficos/02_curva_abc.png)

- **Classe A:** 22 produtos = 80% da receita
- **Classe B:** 36 produtos = 15%
- **Classe C:** 46 produtos = 5%

**Recomendação:** estoque mínimo e alerta de reposição para a classe A. Para a classe C, avaliar quais produtos sair do catálogo ou vender só sob encomenda.

## 3. Estoque parado

33 produtos têm estoque para **mais de 120 dias de venda**, somando **cerca de R$ 53,5 mil em custo**. A lista completa está em [`estoque_parado.csv`](estoque_parado.csv).

**Recomendação:** promoção "leve 3, pague 2" ou kits com produtos da classe A para girar esse estoque, e suspender novas compras desses itens.

## 4. Quando os clientes compram

![Dia da semana](graficos/03_dia_semana.png)

- **Sábado** é o melhor dia (2,4× o domingo); **domingo** é o mais fraco.
- **52% dos pedidos** acontecem entre 14h e 18h.

**Recomendação:** reforçar a equipe aos sábados e à tarde. Avaliar se vale abrir no domingo ou só reduzir o horário.

## 5. Canais de venda

| Canal | Receita | Ticket médio | Pedidos |
|---|---|---|---|
| Loja | R$ 1,72 mi | R$ 107,50 | 15.986 |
| WhatsApp | R$ 0,89 mi | **R$ 186,11** | 4.776 |
| iFood | R$ 0,23 mi | R$ 80,87 | 2.783 |

**Recomendação:** organizar o WhatsApp (catálogo, respostas rápidas, lista de transmissão para clientes fiéis). É o canal com maior ticket e o menos estruturado.

## 6. Clientes

- 62% dos pedidos têm cliente identificado (CPF ou cadastro).
- Entre os identificados, **os 20% melhores clientes geram 71% da receita**.

**Recomendação:** pedir cadastro em 100% das vendas e criar um programa simples de fidelidade para o grupo de melhores clientes.

## 7. Categorias

![Categorias](graficos/04_categorias.png)

Queijos e frios e Cafés e chás puxam a receita. Grãos e cereais têm a melhor margem (47%).

---

## Próximos passos propostos

| Prioridade | Ação | Impacto esperado | Esforço |
|---|---|---|---|
| 1 | Alerta de reposição para os 22 produtos da classe A | Evitar ruptura no que mais vende | Baixo |
| 2 | Promoção para girar o estoque parado | Liberar até R$ 53 mil de caixa | Baixo |
| 3 | Estruturar o atendimento por WhatsApp | Crescer o canal de maior ticket | Médio |
| 4 | Cadastro e fidelidade dos melhores clientes | Aumentar recompra | Médio |
| 5 | Planejamento de compras sazonal | Menos falta em dez, menos sobra em jan | Médio |
