# Simulações financeiras — plataforma de eventos e ingressos

27/set/2026 (revisão 2: novos preços e loja de papelaria/personalizados) · Base: "Modelo de negócios — plataforma de eventos e ingressos.md" (o **modelo**) e "Análise competitiva — plataformas de eventos e ingressos (BR).md"

> **Como ler este documento.** Todo número tem uma origem marcada:
> - **[MODELO]** — definido no documento de modelo de negócios (preço, taxas, prazos, tabela do GeffinPay). Não foi alterado.
> - **[REF]** — número público citado na análise competitiva.
> - **[PREMISSA]** — valor criado aqui para permitir o cálculo, porque o modelo não informa. Todas estão na seção 0 e podem ser alteradas.
> - **[PROJEÇÃO]** — resultado de cálculo sobre modelo + premissas. Não é previsão.
>
> As tabelas são geradas por `simulacao_financeira.py` (mesma pasta). Para mudar uma premissa, edite `P` ou `PERFIS` no topo do script e rode `python3 simulacao_financeira.py`: todas as tabelas são recalculadas juntas. O script confere a própria conta contra as tabelas do modelo (seções 5.1, 6.3 e 8.14) antes de gerar o documento. Os comentários em texto corrido refletem as premissas desta versão.

## Resumo da revisão: o que mudou com os novos preços

| | Antes | Agora [MODELO] |
| --- | --- | --- |
| Taxa Pro | 4,9% por ingresso, mín. R$ 0,99 por ingresso | **6,9% por pedido, mín. R$ 2,99 por pedido** |
| Taxa Premium | 2,9% sem mínimo + R$ 497/mês | **5,9%, mín. R$ 2,99 por pedido + R$ 397/mês** (R$ 497 no mensal) |
| Processamento GeffinPay | Repassado ao comprador, fora da receita | **Incluso na taxa: vira custo da plataforma** |
| Preço para o comprador | Muda conforme o meio de pagamento | Igual em Pix, boleto e cartão até 6x |
| Loja de papelaria e personalizados | Não existia | Markup sobre o custo do fornecedor (plataforma paga o gateway) |

Efeito no cenário Base (mesmos clientes, eventos e premissas das duas versões):

| Cenário | Receita bruta/mês antes | Receita bruta/mês agora | Δ receita | Margem/mês antes | Margem/mês agora só ingressos | Margem/mês agora com loja | Δ margem | Margem % GMV antes | Margem % GMV agora |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | R$ 10.309 | R$ 17.637 | +71,1% | R$ 8.556 | R$ 6.428 | R$ 7.101 | -17,0% | 3,38% | 2,80% |
| 2. Inicial | R$ 45.908 | R$ 82.161 | +79,0% | R$ 38.706 | R$ 32.070 | R$ 33.926 | -12,4% | 3,07% | 2,69% |
| 3. Base | R$ 174.922 | R$ 313.657 | +79,3% | R$ 148.391 | R$ 125.115 | R$ 132.100 | -11,0% | 3,07% | 2,73% |
| 4. Crescimento | R$ 531.553 | R$ 952.804 | +79,2% | R$ 450.799 | R$ 379.303 | R$ 400.808 | -11,1% | 3,07% | 2,73% |
| 5. Escala | R$ 1,78 mi | R$ 3,19 mi | +78,9% | R$ 1,51 mi | R$ 1,26 mi | R$ 1,33 mi | -11,9% | 3,08% | 2,71% |

**Leitura:** o faturamento sobe +79,3% porque agora inclui o processamento, mas cerca de metade da taxa cobrada volta para o GeffinPay. A **margem de contribuição cai -11,0%**, e a loja recupera só uma parte disso. O que sobra por real vendido caiu de ~3,1% para ~2,7% do GMV. Por perfil, a mudança redistribui a margem: os pequenos pioram muito e os corporativos melhoram.

| Perfil | Plano antes | Plano agora | Margem/ano antes | Margem/ano agora | Δ |
| --- | :---: | :---: | ---: | ---: | ---: |
| A — Pequeno organizador | Pro | Pro | R$ 589 | R$ 213 | -63,9% |
| B — Organizador médio | Pro | Pro | R$ 10.663 | R$ 7.326 | -31,3% |
| C — Grande produtor | Premium | Premium | R$ 188.248 | R$ 189.337 | +0,6% |
| D — Corporativo / congresso | Premium | Premium | R$ 36.550 | R$ 43.072 | +17,8% |
| E — Comunidade / meetup | Pro | Pro | R$ 153 | R$ 39 | -74,6% |
| F — Festas e casas com promoters | Premium | Premium | R$ 20.826 | R$ 15.522 | -25,5% |

Para o comprador, o novo preço é mais barato que o antigo em qualquer pagamento no cartão. No Pix, é mais barato entre ~R$ 30 e ~R$ 125 e mais caro fora dessa faixa (ingresso barato avulso e ingressos caros):

| Ingresso (1 por pedido) | Antes: Pix | Antes: cartão à vista | Antes: 2x–6x | Agora: qualquer meio |
| --- | ---: | ---: | ---: | ---: |
| R$ 10 | R$ 13,48 | R$ 11,96 | R$ 12,02 | **R$ 12,99** |
| R$ 30 | R$ 33,96 | R$ 33,29 | R$ 33,46 | **R$ 32,99** |
| R$ 60 | R$ 65,43 | R$ 66,07 | R$ 66,41 | **R$ 64,14** |
| R$ 100 | R$ 107,39 | R$ 109,77 | R$ 110,34 | **R$ 106,90** |
| R$ 300 | R$ 317,19 | R$ 328,29 | R$ 330,01 | **R$ 320,70** |

## 0. Premissas usadas (editáveis)

| # | Premissa | Valor | Por que foi necessária |
| --- | --- | ---: | --- |
| P1 | Pedidos reembolsados até D+7 (taxa devolvida; custo do gateway debitado do produtor, como no modelo 9.8) | 3% | O modelo devolve a taxa, mas não estima o volume |
| P2 | GMV antecipado para D+1 | 10% do GMV | O modelo cobra antecipação, mas não estima adesão |
| P3 | Custo de funding da antecipação | 0,2% do valor antecipado (~1% a.m. por 6 dias) | O modelo não diz quem financia a antecipação |
| P4 | Tributos sobre receita (PIS 0,65% + COFINS 3% + ISS 5%) | 8,65% da receita bruta | O modelo não menciona regime tributário. IRPJ/CSLL ficam abaixo da margem de contribuição. Validar com contador |
| P5 | Custo por inscrito (e-mails, QR, armazenamento) | R$ 0,05 | O modelo lista o custo, sem valor |
| P6 | Custo por evento Grátis/Pro (suporte por chat, IA) | R$ 10 | Idem |
| P7 | Custo por evento Premium (plantão no dia, IA ilimitada, leads) | R$ 250 | Idem |
| P8 | Perda com chargeback não recuperada do produtor | 0,05% do GMV | O modelo debita do produtor; a perda é o que sobra quando ele não tem saldo |
| P9 | Mix de pagamento | Pix/boleto 50%, cartão à vista 35%, 2x–6x 15% | **Agora define a margem**: o gateway saiu do comprador e entrou no custo da plataforma |
| P10 | Ingressos por pedido | 1,1 a 2,0 conforme o perfil (seção 3) | **Agora define a receita**: o mínimo é por pedido |
| P11 | Taxa repassada ao comprador | Sempre | Como nas tabelas do modelo. Se o produtor absorver, o gateway incide sobre um total menor e a margem sobe um pouco |
| P12 | Retenção anual de clientes (LTV) | 60% no caso base; tabelas com 30% a 85% | Sem dado de retenção |
| P13 | Perfis, cenários, uso da loja por perfil | ver seções 3 e 4 | O modelo define segmentos, não volumes |
| P14 | Markup médio da loja; frete | 30%; 6% do custo do fornecedor | O modelo sugere 20–40% (piso 12%); exemplos do modelo têm frete de 3% a 8% |
| P15 | Custo de mediação/suporte por pedido da loja | R$ 15 | O modelo prevê mediação de defeitos, sem custo |
| P16 | Sem sazonalidade: mensal = anual ÷ 12 | — | Simplificação; ver seção 14 |
| P17 | Cliente escolhe o plano que sai mais barato para ele (Premium anual) | — | O modelo apresenta o ponto de equilíbrio; supomos que o produtor o calcule |
| P18 | Fora do cálculo: upsell ao participante, Enterprise, pagamento da loja com saldo de vendas, receita de float | — | Sem dados no modelo |

**Não usados por falta de dado (e não inventados):** custos fixos, CAC, churn real, conversão do checkout, custo da transferência interna no GeffinPay. Onde são necessários, o documento mostra a fórmula e o dado que falta.

## 1. O modelo de negócio atual

### 1.1 Premissas extraídas [MODELO]

| Pergunta | Resposta no modelo |
| --- | --- |
| Quem paga | Ingressos: o **comprador** (se o produtor repassar a taxa) ou o **produtor** (se absorver). Mensalidade Premium e loja: sempre o **produtor** |
| Pelo que paga | Taxa única sobre cada pedido pago (ingressos + upsell), com processamento incluso; mensalidade Premium; antecipação D+1; itens da loja (markup) |
| Quando paga | Ingressos: na compra, com a parte da plataforma liquidada via split no D+7. Loja: split no pagamento. Premium: mensal |
| Unidade de cobrança | **Pedido** (taxa única e mínimo); **mês** (Premium); **valor antecipado** (antecipação); **pedido de compra da loja** (markup sobre o custo do fornecedor) |
| Taxa percentual | Pro 6,9%; Premium 5,9%; Enterprise negociada, com piso no custo do gateway |
| Taxa fixa | **Mínimo de R$ 2,99 por pedido** (Pro e Premium), definido como Pix R$ 2,49 + R$ 0,50. Parcelas extras do Pix recorrente: R$ 2,49 cada, pagas pelo comprador, sem margem |
| Mensalidade | Premium: R$ 397/mês (anual) ou R$ 497/mês (mensal) |
| Serviços adicionais | Antecipação (1,99% Pro, 1,49% Premium); loja de papelaria, brindes e personalizados; crachás nominais automáticos; upsell sob demanda |
| Receitas recorrentes | Mensalidade Premium (e Enterprise) |
| Receitas transacionais | Taxa única (principal); antecipação; markup da loja; 6,9% sobre o upsell vendido ao participante |
| Receitas financeiras | Antecipação. **Não há receita de float prevista** |
| Custos diretamente ligados à transação | **GeffinPay de cada pedido de ingresso e de cada pedido da loja (agora da plataforma)**; taxa devolvida em reembolso até D+7; chargeback sem saldo do produtor; funding da antecipação, se for da plataforma |
| Custos variáveis | Listados sem valor: gateway (pior caso na seção 6.3 do modelo), e-mail, IA, armazenamento do CFP, suporte no dia do evento, taxa devolvida em reembolso, mediação da loja |
| Custos fixos | **Não informados** |

### 1.2 Inconsistências e lacunas encontradas (antes dos cálculos)

1. **O "pior caso nunca negativo" do modelo ignora tributos.** Sobre a taxa de R$ 2,99 incidem ~R$ 0,26 de PIS/COFINS/ISS (P4). No Pro, o pior caso vai de R$ 0,42 para ~R$ 0,16 por pedido. No **Premium, o pior caso (R$ 0,09) fica negativo (~−R$ 0,17)**. O modelo diz que a mensalidade cobre essa faixa, o que vale para o assinante como um todo, não para o pedido.
2. **Faturar o processamento aumenta a base de tributos.** Como o gateway agora está dentro da taxa da plataforma, PIS, COFINS e ISS incidem também sobre a parte que vai para o GeffinPay: cerca de R$ 12 mil/mês no cenário Base (seção 14), perto de 9% da margem. Vale validar com o contador se é possível faturar só a parte líquida.
3. **"Cobre o gateway sem subsídio" não quer dizer "cobre o custo".** Num pedido típico de R$ 40 a R$ 75, depois do gateway sobram 1,2% a 2,7% do valor (seção 2). Com os outros custos variáveis, eventos pequenos e baratos ficam perto de zero ou negativos (seção 7).
4. **O Premium continua sendo desconto por volume.** Com o equilíbrio em R$ 39.700/mês, quem passa desse ponto migra e passa a pagar menos. A perda agora é menor que na versão anterior (1 p.p. em vez de 2 p.p.), mas os clientes Premium também custam mais para operar (P7). Abaixo de R$ 50,68 por pedido, o Premium não dá desconto nenhum, porque o mínimo é o mesmo.
5. **Continua possível "entrar e sair" do Premium mensal.** O equilíbrio do mensal é R$ 49.700 num mês. Um congresso com R$ 300 mil vendidos em 2 meses paga R$ 994 de mensalidade e economiza R$ 3.000 de taxa. No anual, o equilíbrio é R$ 476.400 por ano.
6. **Repasse em D+7 no cartão × liquidação do GeffinPay** (já sinalizado no modelo). Se o cartão liquidar em D+30, a plataforma financia a diferença: cerca de R$ 1,85 mi no Base (seção 14).
7. **Quem financia a antecipação não está definido.** Se for a plataforma, ela assume risco de crédito e precisa de caixa.
8. **Loja: o gateway incide sobre o total, mas a plataforma só recebe o markup.** Com o piso de 12%, a margem no cartão parcelado é ~6,5% do custo do fornecedor antes de tributos (o modelo confirma) e ~5,5% depois. O custo da transferência interna (pagamento com saldo) ainda é desconhecido e pode consumir essa margem.
9. **Reembolso: o modelo supõe que o custo do gateway do pedido reembolsado sai do saldo do produtor** (premissa a validar). Se ficar com a plataforma, o custo extra seria de ~R$ 4 mil/mês no Base (3% do gateway).
10. **Faltam custos fixos, CAC e retenção.** Sem eles não há lucro, payback nem LTV reais.
11. **Eventos gratuitos:** continuam sem receita de ingresso, mas agora podem gerar receita pela loja (crachás, brindes). É a primeira receita que também vem do funil gratuito.

## 2. Análise da precificação

### 2.1 Fórmulas [MODELO]

```
Taxa por pedido (Pro)       = max(valor do pedido × 6,9% ; R$ 2,99)
Taxa por pedido (Premium)   = max(valor do pedido × 5,9% ; R$ 2,99)     (+ R$ 397 por cliente/mês)
Custo GeffinPay do pedido   = Pix/boleto: R$ 2,49
                              cartão à vista: R$ 0,49 + 3,99% × (pedido + taxa)
                              cartão 2x–6x:   R$ 0,49 + 4,49% × (pedido + taxa)
Margem do pedido            = taxa − custo GeffinPay
Antecipação                 = valor antecipado × 1,99% (Pro) ou 1,49% (Premium)
Loja                        = receita: custo do fornecedor × markup
                              custo: GeffinPay sobre (custo × (1 + markup) + frete)

Receita bruta          = taxas × (1 − reembolsos) + mensalidades + antecipação + markup da loja
Receita líquida        = receita bruta − tributos
Margem de contribuição = receita líquida − gateway − outros custos variáveis
```

O Pro cobra o mínimo em pedidos até **R$ 43,33**; o Premium, até **R$ 50,68**. A fórmula sugerida no pedido ("preço × taxa + taxa fixa") não é a do modelo: é **o maior** entre percentual e mínimo, calculado **por pedido**, e o processamento agora sai da taxa.

### 2.2 Economia por pedido (taxa repassada)

| Pedido | Taxa Pro | Taxa % do pedido | Margem Pix | Margem cartão | Margem 2x–6x | Margem no mix | Margem % do pedido | Taxa Premium | Margem Premium no mix | Versão anterior: receita líquida (4,9%, mín. R$ 0,99/ingresso) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 × R$ 10,00 | R$ 2,99 | 29,9% | R$ 0,50 | R$ 1,98 | R$ 1,92 | **R$ 1,23** | **12,31%** | R$ 2,99 | R$ 1,23 | R$ 0,99 |
| 4 × R$ 10,00 | R$ 2,99 | 7,5% | R$ 0,50 | R$ 0,78 | R$ 0,57 | **R$ 0,61** | **1,53%** | R$ 2,99 | R$ 0,61 | R$ 3,96 |
| 1 × R$ 30,00 | R$ 2,99 | 10,0% | R$ 0,50 | R$ 1,18 | R$ 1,02 | **R$ 0,82** | **2,72%** | R$ 2,99 | R$ 0,82 | R$ 1,47 |
| 2 × R$ 30,00 | R$ 4,14 | 6,9% | R$ 1,65 | R$ 1,09 | R$ 0,77 | **R$ 1,32** | **2,20%** | R$ 3,54 | R$ 0,73 | R$ 2,94 |
| 1 × R$ 43,33 | R$ 2,99 | 6,9% | R$ 0,50 | R$ 0,65 | R$ 0,42 | **R$ 0,54** | **1,25%** | R$ 2,99 | R$ 0,54 | R$ 2,12 |
| 1 × R$ 60,00 | R$ 4,14 | 6,9% | R$ 1,65 | R$ 1,09 | R$ 0,77 | **R$ 1,32** | **2,20%** | R$ 3,54 | R$ 0,73 | R$ 2,94 |
| 1 × R$ 100,00 | R$ 6,90 | 6,9% | R$ 4,41 | R$ 2,14 | R$ 1,61 | **R$ 3,20** | **3,20%** | R$ 5,90 | R$ 2,22 | R$ 4,90 |
| 1 × R$ 300,00 | R$ 20,70 | 6,9% | R$ 18,21 | R$ 7,41 | R$ 5,81 | **R$ 12,57** | **4,19%** | R$ 17,70 | R$ 9,63 | R$ 14,70 |
| 1 × R$ 1.000,00 | R$ 69,00 | 6,9% | R$ 66,51 | R$ 25,86 | R$ 20,51 | **R$ 45,38** | **4,54%** | R$ 59,00 | R$ 35,59 | R$ 49,00 |

A última coluna é o que a versão anterior deixava na plataforma pelo mesmo pedido (o processamento era do comprador). **Só em pedidos muito baratos e avulsos a nova regra rende mais**; na faixa de R$ 40 a R$ 100 ela rende 35% a 75% menos por pedido.

### 2.3 Respostas

| Pergunta | Resposta |
| --- | --- |
| Taxa efetiva cobrada | 6,9% do pedido a partir de R$ 43,33; abaixo disso, R$ 2,99 fixos (29,9% num pedido de R$ 10). Premium: 5,9% a partir de R$ 50,68 + mensalidade diluída |
| Taxa efetiva que fica com a plataforma | Depois do gateway, 1,2% a 4,5% do pedido no mix de pagamento em pedidos a partir de R$ 40; 12% no pedido avulso de R$ 10 (tabela acima) |
| Valor mínimo | Sim: R$ 2,99 **por pedido**, nos dois planos |
| Valor máximo | Não há teto. O teto prático é o Premium ou o Enterprise |
| Gratuitos × pagos | Gratuito não paga taxa. Pode comprar na loja |
| Pequenos × grandes | Mesma taxa; acima de R$ 39.700/mês o Premium sai mais barato para o produtor |
| Ocasionais × recorrentes | O preço não diferencia; só o volume (Premium) |
| Planos | Grátis, Pro, Premium, Enterprise |
| Serviços adicionais | Antecipação e loja |
| Impacto no organizador (se absorver) | Perde 6,9% (ou R$ 2,99 por pedido), já com processamento. Antes eram 4,9% + processamento à parte |
| Impacto no participante (se repassada) | Paga 6,9% ou R$ 2,99 por pedido, igual em qualquer meio. Ingresso de R$ 100: R$ 106,90 (antes, R$ 107,39 no Pix e R$ 109,77 no cartão) |
| Quem absorve | O produtor escolhe. Em AC, RR, ES, RJ e Fortaleza a lei pode obrigá-lo a absorver |
| Ticket necessário para gerar receita | Receita cobrada = pedidos × max(6,9% × pedido; R$ 2,99); margem = isso − gateway. Ex.: R$ 10 mil/mês de margem de pedido exigem ~3.100 pedidos de R$ 100 ou ~800 de R$ 300 no mix, contra ~18.500 pedidos de R$ 43 (margem de R$ 0,54 cada) |

## 3. Perfis de clientes [PREMISSA P13]

Referências públicas para calibrar [REF]: a Doity declara R$ 350 mi em vendas, 25 mi de inscrições e 300 mil eventos (~83 inscrições por evento, ~R$ 14 por inscrição, incluindo gratuitas). A e-Inscrição declara 7,8 mi de inscrições em 117 mil eventos (~67 por evento). O evento típico do mercado é pequeno; os perfis abaixo têm médias maiores e precisam ser validados.

- **A — Pequeno organizador:** independentes, eventos locais, 3/ano, 1,5 ingresso por pedido.
- **B — Organizador médio:** empresas, comunidades estruturadas, instituições, 6/ano.
- **C — Grande produtor:** milhares de pessoas, 10 eventos/ano, compras em grupo (1,8 por pedido).
- **D — Corporativo/congresso:** ticket alto, inscrição individual (1,1 por pedido), 15% de cortesias; maior comprador da loja (crachás, kits).
- **E — Comunidade/meetup:** mensal, 70% gratuito.
- **F — Festas e casas com promoters:** mensal, 100% pago, ticket R$ 60, 2 ingressos por pedido.

| Perfil | Eventos/ano | Inscritos/evento | % pagos | Ticket | Ingressos/pedido | GMV/ano | Plano | Receita ingressos/ano | Custo gateway/ano | Receita loja/ano | Receita bruta/ano | Take rate líquido do gateway | Margem contrib./ano | Margem/evento |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 3 | 150 | 80% | R$ 40 | 1,5 | R$ 14.400 | Pro | R$ 992 | R$ 656 | R$ 36 | R$ 1.028 | 2,14% | R$ 213 | R$ 71 |
| B — Organizador médio | 6 | 600 | 85% | R$ 80 | 1,5 | R$ 244.800 | Pro | R$ 16.872 | R$ 8.203 | R$ 675 | R$ 17.547 | 3,34% | R$ 7.326 | R$ 1.221 |
| C — Grande produtor | 10 | 5.000 | 95% | R$ 150 | 1,8 | R$ 7,12 mi | Premium | R$ 423.144 | R$ 189.643 | R$ 3.000 | R$ 426.144 | 3,06% | R$ 189.337 | R$ 18.934 |
| D — Corporativo / congresso | 4 | 800 | 85% | R$ 450 | 1,1 | R$ 1,22 mi | Premium | R$ 76.637 | R$ 29.601 | R$ 5.760 | R$ 82.397 | 3,30% | R$ 43.072 | R$ 10.768 |
| E — Comunidade / meetup | 12 | 80 | 30% | R$ 25 | 1,2 | R$ 7.200 | Pro | R$ 710 | R$ 506 | R$ 108 | R$ 818 | 2,64% | R$ 39 | R$ 3 |
| F — Festas e casas com promoters | 12 | 1.000 | 100% | R$ 60 | 2,0 | R$ 720.000 | Premium | R$ 47.042 | R$ 23.982 | R$ 810 | R$ 47.852 | 2,39% | R$ 15.522 | R$ 1.293 |

Uso da loja por perfil [PREMISSA]:

| Perfil | % dos eventos que compram | Custo médio do fornecedor por compra | Markup | Compras/ano | Receita loja/ano | Custo (gateway + mediação)/ano | Margem loja/ano (antes de tributos) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 10% | R$ 400 | 30% | 0,3 | R$ 36 | R$ 8 | R$ 28 |
| B | 25% | R$ 1.500 | 30% | 1,5 | R$ 675 | R$ 88 | R$ 587 |
| C | 20% | R$ 5.000 | 30% | 2,0 | R$ 3.000 | R$ 315 | R$ 2.686 |
| D | 60% | R$ 8.000 | 30% | 2,4 | R$ 5.760 | R$ 580 | R$ 5.180 |
| E | 10% | R$ 300 | 30% | 1,2 | R$ 108 | R$ 30 | R$ 78 |
| F | 15% | R$ 1.500 | 30% | 1,8 | R$ 810 | R$ 106 | R$ 704 |

Plano que cada perfil escolheria e o efeito na margem da plataforma:

| Perfil | Receita bruta se Pro | Receita bruta se Premium | Margem se Pro | Margem se Premium | Diferença de margem (Pro − Premium) | Plano racional p/ o cliente |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | R$ 1.028 | R$ 5.646 | R$ 213 | R$ 3.713 | −R$ 3.501 | Pro |
| B | R$ 17.547 | R$ 19.814 | R$ 7.326 | R$ 8.007 | −R$ 680 | Pro |
| C | R$ 494.055 | R$ 426.144 | R$ 252.343 | R$ 189.337 | R$ 63.006 | Premium |
| D | R$ 90.118 | R$ 82.397 | R$ 50.840 | R$ 43.072 | R$ 7.767 | Premium |
| E | R$ 818 | R$ 5.579 | R$ 39 | R$ 1.507 | −R$ 1.469 | Pro |
| F | R$ 50.432 | R$ 47.852 | R$ 20.614 | R$ 15.522 | R$ 5.092 | Premium |

Leitura: um grande produtor (C) no Premium gera a margem de ~890 pequenos organizadores. Ao migrar do Pro para o Premium, ele reduz a margem em ~25% (1 p.p. de taxa + custo de operação Premium). O pequeno organizador (A) deixa só ~R$ 213/ano de margem, e a comunidade (E) praticamente nada: o mínimo de R$ 2,99 cobre o Pix com R$ 0,50 de sobra, e o resto some em e-mails e suporte.

## 4. Cenários de volume [PROJEÇÃO]

Clientes por perfil em cada cenário (os mesmos da versão anterior, para comparar):

| Cenário | A | B | C | D | E | F | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 20 | 3 | 0 | 1 | 10 | 1 | 35 |
| 2. Inicial | 50 | 10 | 1 | 2 | 30 | 3 | 96 |
| 3. Base | 150 | 40 | 4 | 8 | 80 | 10 | 292 |
| 4. Crescimento | 500 | 120 | 12 | 25 | 250 | 30 | 937 |
| 5. Escala | 2.000 | 400 | 40 | 80 | 1.000 | 100 | 3.620 |

### Anual

| Cenário | Clientes | Eventos | Inscritos | Ingressos pagos | Ticket médio | GMV | Receita ingressos | Receita loja | Receita bruta | Tributos | Receita líquida | Custo gateway | Outros custos variáveis | Margem contrib. | MC % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 214 | 44.600 | 33.980 | R$ 89 | R$ 3,04 mi | R$ 201.247 | R$ 10.395 | R$ 211.642 | R$ 18.307 | R$ 193.335 | R$ 96.369 | R$ 11.753 | R$ 85.214 | 40% |
| 2. Inicial | 96 | 624 | 179.700 | 146.180 | R$ 103 | R$ 15,12 mi | R$ 957.196 | R$ 28.740 | R$ 985.936 | R$ 85.283 | R$ 900.653 | R$ 450.792 | R$ 42.753 | R$ 407.107 | 41% |
| 3. Base | 292 | 1.842 | 633.900 | 531.200 | R$ 109 | R$ 58,02 mi | R$ 3,66 mi | R$ 107.220 | R$ 3,76 mi | R$ 325.576 | R$ 3,44 mi | R$ 1,70 mi | R$ 150.930 | R$ 1,59 mi | 42% |
| 4. Crescimento | 937 | 5.800 | 1.937.000 | 1.617.200 | R$ 109 | R$ 176,08 mi | R$ 11,10 mi | R$ 330.300 | R$ 11,43 mi | R$ 989.011 | R$ 10,44 mi | R$ 5,17 mi | R$ 460.963 | R$ 4,81 mi | 42% |
| 5. Escala | 3.620 | 22.320 | 6.756.000 | 5.549.600 | R$ 106 | R$ 588,84 mi | R$ 37,20 mi | R$ 1,11 mi | R$ 38,32 mi | R$ 3,31 mi | R$ 35,00 mi | R$ 17,45 mi | R$ 1,59 mi | R$ 15,97 mi | 42% |

### Mensal (anual ÷ 12)

| Cenário | Clientes | Eventos | Inscritos | Ingressos pagos | Ticket médio | GMV | Receita ingressos | Receita loja | Receita bruta | Tributos | Receita líquida | Custo gateway | Outros custos variáveis | Margem contrib. | MC % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 18 | 3.717 | 2.832 | R$ 89 | R$ 253.200 | R$ 16.771 | R$ 866 | R$ 17.637 | R$ 1.526 | R$ 16.111 | R$ 8.031 | R$ 979 | R$ 7.101 | 40% |
| 2. Inicial | 96 | 52 | 14.975 | 12.182 | R$ 103 | R$ 1,26 mi | R$ 79.766 | R$ 2.395 | R$ 82.161 | R$ 7.107 | R$ 75.054 | R$ 37.566 | R$ 3.563 | R$ 33.926 | 41% |
| 3. Base | 292 | 154 | 52.825 | 44.267 | R$ 109 | R$ 4,83 mi | R$ 304.722 | R$ 8.935 | R$ 313.657 | R$ 27.131 | R$ 286.526 | R$ 141.848 | R$ 12.578 | R$ 132.100 | 42% |
| 4. Crescimento | 937 | 483 | 161.417 | 134.767 | R$ 109 | R$ 14,67 mi | R$ 925.279 | R$ 27.525 | R$ 952.804 | R$ 82.418 | R$ 870.387 | R$ 431.165 | R$ 38.414 | R$ 400.808 | 42% |
| 5. Escala | 3.620 | 1.860 | 563.000 | 462.467 | R$ 106 | R$ 49,07 mi | R$ 3,10 mi | R$ 92.650 | R$ 3,19 mi | R$ 276.200 | R$ 2,92 mi | R$ 1,45 mi | R$ 132.112 | R$ 1,33 mi | 42% |

Fórmulas na seção 2.1. "Outros custos variáveis" = inscritos × R$ 0,05 + eventos × (R$ 10 ou R$ 250) + 0,05% × GMV + funding da antecipação + custo da loja. **A margem de contribuição (~42%) não é lucro**: dela saem os custos fixos, que não foram informados. Ela caiu de ~85% porque o gateway entrou no custo; o número comparável entre as versões é a margem em reais ou em % do GMV.

## 5. Receita por quantidade de ingressos pagos

Ticket médio de R$ 80 e 1,5 ingresso por pedido **[PREMISSA]** (pedido de R$ 120). A coluna Premium supõe **um único cliente vendendo esse volume em um mês**.

| Ingressos pagos | Ticket médio | Volume (GMV) | Taxa Pro cobrada (6,9%) | Custo gateway | Pro líquido do gateway | Premium líquido do gateway (+ R$ 397, 1 cliente/mês) | Pro após reembolsos, tributos e gateway |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | R$ 80 | R$ 8.000 | R$ 552 | R$ 276 | R$ 276 | R$ 594 | R$ 221 |
| 500 | R$ 80 | R$ 40.000 | R$ 2.760 | R$ 1.382 | R$ 1.378 | R$ 1.383 | R$ 1.105 |
| 1.000 | R$ 80 | R$ 80.000 | R$ 5.520 | R$ 2.764 | R$ 2.756 | R$ 2.370 | R$ 2.211 |
| 5.000 | R$ 80 | R$ 400.000 | R$ 27.600 | R$ 13.818 | R$ 13.782 | R$ 10.262 | R$ 11.053 |
| 10.000 | R$ 80 | R$ 800.000 | R$ 55.200 | R$ 27.636 | R$ 27.564 | R$ 20.127 | R$ 22.106 |
| 50.000 | R$ 80 | R$ 4,00 mi | R$ 276.000 | R$ 138.180 | R$ 137.820 | R$ 99.045 | R$ 110.528 |
| 100.000 | R$ 80 | R$ 8,00 mi | R$ 552.000 | R$ 276.360 | R$ 275.640 | R$ 197.693 | R$ 221.055 |
| 500.000 | R$ 80 | R$ 40,00 mi | R$ 2,76 mi | R$ 1,38 mi | R$ 1,38 mi | R$ 986.878 | R$ 1,11 mi |
| 1.000.000 | R$ 80 | R$ 80,00 mi | R$ 5,52 mi | R$ 2,76 mi | R$ 2,76 mi | R$ 1,97 mi | R$ 2,21 mi |

A partir de ~1.000 ingressos/mês a R$ 80 (R$ 80 mil de GMV) o Premium já é melhor para o produtor, e a margem da plataforma com esse cliente cai 14% a 29%.

## 6. Receita por ticket médio × volume (Pro, 1,5 ingresso por pedido)

**Taxa cobrada** (faturamento, antes de gateway, reembolsos e tributos):

| Ingressos pagos | Ticket R$ 10 | Ticket R$ 20 | Ticket R$ 50 | Ticket R$ 100 | Ticket R$ 200 | Ticket R$ 500 | Ticket R$ 1.000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | R$ 199 | R$ 199 | R$ 345 | R$ 690 | R$ 1.380 | R$ 3.450 | R$ 6.900 |
| 500 | R$ 997 | R$ 997 | R$ 1.725 | R$ 3.450 | R$ 6.900 | R$ 17.250 | R$ 34.500 |
| 1.000 | R$ 1.993 | R$ 1.993 | R$ 3.450 | R$ 6.900 | R$ 13.800 | R$ 34.500 | R$ 69.000 |
| 5.000 | R$ 9.967 | R$ 9.967 | R$ 17.250 | R$ 34.500 | R$ 69.000 | R$ 172.500 | R$ 345.000 |
| 10.000 | R$ 19.933 | R$ 19.933 | R$ 34.500 | R$ 69.000 | R$ 138.000 | R$ 345.000 | R$ 690.000 |
| 50.000 | R$ 99.667 | R$ 99.667 | R$ 172.500 | R$ 345.000 | R$ 690.000 | R$ 1,73 mi | R$ 3,45 mi |
| 100.000 | R$ 199.333 | R$ 199.333 | R$ 345.000 | R$ 690.000 | R$ 1,38 mi | R$ 3,45 mi | R$ 6,90 mi |
| **Receita por ingresso** | **R$ 1,99** | **R$ 1,99** | **R$ 3,45** | **R$ 6,90** | **R$ 13,80** | **R$ 34,50** | **R$ 69,00** |
| **Take rate cobrado** | **19,93%** | **9,97%** | **6,90%** | **6,90%** | **6,90%** | **6,90%** | **6,90%** |

**Margem depois do gateway** (o que fica com a plataforma, antes de reembolsos, tributos e outros custos):

| Ingressos pagos | Ticket R$ 10 | Ticket R$ 20 | Ticket R$ 50 | Ticket R$ 100 | Ticket R$ 200 | Ticket R$ 500 | Ticket R$ 1.000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | R$ 75 | R$ 54 | R$ 135 | R$ 369 | R$ 838 | R$ 2.244 | R$ 4.588 |
| 500 | R$ 376 | R$ 272 | R$ 675 | R$ 1.847 | R$ 4.191 | R$ 11.221 | R$ 22.939 |
| 1.000 | R$ 752 | R$ 545 | R$ 1.350 | R$ 3.694 | R$ 8.381 | R$ 22.443 | R$ 45.878 |
| 5.000 | R$ 3.759 | R$ 2.724 | R$ 6.751 | R$ 18.469 | R$ 41.905 | R$ 112.213 | R$ 229.392 |
| 10.000 | R$ 7.517 | R$ 5.447 | R$ 13.503 | R$ 36.938 | R$ 83.810 | R$ 224.425 | R$ 458.784 |
| 50.000 | R$ 37.587 | R$ 27.237 | R$ 67.513 | R$ 184.692 | R$ 419.050 | R$ 1,12 mi | R$ 2,29 mi |
| 100.000 | R$ 75.174 | R$ 54.474 | R$ 135.025 | R$ 369.384 | R$ 838.101 | R$ 2,24 mi | R$ 4,59 mi |
| **Margem por ingresso** | **R$ 0,75** | **R$ 0,54** | **R$ 1,35** | **R$ 3,69** | **R$ 8,38** | **R$ 22,44** | **R$ 45,88** |
| **Take rate líquido** | **7,52%** | **2,72%** | **2,70%** | **3,69%** | **4,19%** | **4,49%** | **4,59%** |
| Versão anterior (4,9%, mín. R$ 0,99) | 9,90% | 4,95% | 4,90% | 4,90% | 4,90% | 4,90% | 4,90% |

Leitura:

- Até R$ 43,33 por pedido (aqui, tickets até ~R$ 29), a taxa é fixa e a margem por pedido é de R$ 0,50 a R$ 1,98, conforme o meio de pagamento.
- **A faixa de R$ 20 a R$ 50 é a pior para a plataforma**: o take rate líquido fica em ~2,7%, contra 4,9% na versão anterior.
- Acima de R$ 200, o take rate líquido se aproxima de 4,2% a 4,6%, porque o Pix fixo de R$ 2,49 se dilui. Mesmo assim, fica abaixo dos 4,9% da versão anterior.
- **A receita ainda é quase proporcional ao GMV**, mas agora a margem depende muito do mix de pagamento e do ticket.

## 7. Tipos de evento [PROJEÇÃO]

### 7.1 Ingressos

100% dos inscritos pagantes. Ingressos por pedido informados em cada linha [PREMISSA]. Premium mostrado só quando é mais barato para o produtor (1 mês de plano mensal, R$ 497). O custo do gateway agora é da plataforma.

| Evento | Plano | GMV | Receita bruta | Taxa efetiva | Custo gateway | Tributos | Receita líquida | Outros custos variáveis | Margem contrib. | Margem % do GMV | MC % |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Meetup pago (100 × R$ 20, 1,2/pedido) | Pro | R$ 2.000 | R$ 246 | 12,28% | R$ 166 | R$ 21 | R$ 224 | R$ 16 | R$ 42 | 2,12% | 17% |
| Workshop (200 × R$ 100, 1,2/pedido) | Pro | R$ 20.000 | R$ 1.378 | 6,89% | R$ 670 | R$ 119 | R$ 1.259 | R$ 34 | R$ 555 | 2,77% | 40% |
| Conferência (1.000 × R$ 150, 1,3/pedido) | Pro | R$ 150.000 | R$ 10.338 | 6,89% | R$ 4.331 | R$ 894 | R$ 9.444 | R$ 165 | R$ 4.947 | 3,30% | 48% |
| Conferência (1.000 × R$ 150, 1,3/pedido) | Premium | R$ 150.000 | R$ 9.305 | 6,20% | R$ 4.301 | R$ 805 | R$ 8.500 | R$ 405 | R$ 3.794 | 2,53% | 41% |
| Congresso (5.000 × R$ 300, 1,2/pedido) | Pro | R$ 1,50 mi | R$ 103.380 | 6,89% | R$ 38.219 | R$ 8.942 | R$ 94.438 | R$ 1.310 | R$ 54.909 | 3,66% | 53% |
| Congresso (5.000 × R$ 300, 1,2/pedido) | Premium | R$ 1,50 mi | R$ 88.577 | 5,91% | R$ 37.918 | R$ 7.662 | R$ 80.915 | R$ 1.550 | R$ 41.448 | 2,76% | 47% |
| Grande evento (20.000 × R$ 500, 2,0/pedido) | Pro | R$ 10,00 mi | R$ 689.200 | 6,89% | R$ 229.098 | R$ 59.616 | R$ 629.584 | R$ 8.010 | R$ 392.477 | 3,92% | 57% |
| Grande evento (20.000 × R$ 500, 2,0/pedido) | Premium | R$ 10,00 mi | R$ 587.697 | 5,88% | R$ 227.090 | R$ 50.836 | R$ 536.861 | R$ 8.250 | R$ 301.522 | 3,02% | 51% |
| Meetup a R$ 10 (avulso) (100 × R$ 10, 1,0/pedido) | Pro | R$ 1.000 | R$ 292 | 29,20% | R$ 171 | R$ 25 | R$ 267 | R$ 16 | R$ 80 | 8,04% | 28% |
| Meetup a R$ 10 (grupos de 4) (100 × R$ 10, 4,0/pedido) | Pro | R$ 1.000 | R$ 74 | 7,45% | R$ 58 | R$ 6 | R$ 68 | R$ 16 | −R$ 5 | -0,54% | -7% |

Leitura:

- **Meetup de R$ 10 avulso** paga o mínimo (29,2% do GMV). É a maior margem proporcional, mas também o preço mais alto para o comprador (R$ 12,99, contra R$ 11,00 na Doity).
- **Meetup de R$ 10 em grupos de 4** é o argumento de venda do modelo (R$ 10,75 por pessoa), mas **dá margem negativa**: R$ 2,99 por pedido menos o gateway não cobre R$ 0,05 por inscrito e R$ 10 por evento. Dá para aceitar como aquisição, não como receita.
- **Conferência, congresso e grande evento** têm as melhores margens em % do GMV (3,3% a 3,9% no Pro). O Premium reduz a margem desses eventos em 23% a 25%.

### 7.2 Loja de papelaria e personalizados

Exemplos do modelo (seção 8.14), com a margem no mix de pagamento e depois de tributos e mediação:

| Pedido | Custo fornecedor | Markup | Produtor paga (com frete) | Markup (receita) | Margem Pix | Margem cartão 6x | Margem no mix | Margem após tributos e mediação |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 200 crachás a R$ 2,50 | R$ 500 | 35% | R$ 715 | R$ 175,00 | R$ 172,51 | R$ 142,41 | R$ 158,71 | R$ 128,57 |
| 500 canetas a R$ 1,80 | R$ 900 | 30% | R$ 1.230 | R$ 270,00 | R$ 267,51 | R$ 214,28 | R$ 243,05 | R$ 204,69 |
| 50 canecas a R$ 18 | R$ 900 | 30% | R$ 1.220 | R$ 270,00 | R$ 267,51 | R$ 214,73 | R$ 243,26 | R$ 204,90 |
| 100 camisetas a R$ 28 | R$ 2.800 | 25% | R$ 3.590 | R$ 700,00 | R$ 697,51 | R$ 538,32 | R$ 624,20 | R$ 548,65 |

Receita mensal da loja no cenário Base, conforme adoção e markup médio [PROJEÇÃO]:

| Adoção da loja (Base) | Markup 12% | Markup 20% | Markup 30% | Markup 40% |
| --- | ---: | ---: | ---: | ---: |
| 0,5× a adoção base | R$ 1.787 | R$ 2.978 | R$ 4.468 | R$ 5.957 |
| 1,0× a adoção base | R$ 3.574 | R$ 5.957 | R$ 8.935 | R$ 11.913 |
| 1,5× a adoção base | R$ 5.361 | R$ 8.935 | R$ 13.402 | R$ 17.870 |
| 2,0× a adoção base | R$ 6.636 | R$ 11.060 | R$ 16.590 | R$ 22.120 |

Leitura:

- A loja rende ~R$ 8.935/mês no Base: **3% da receita bruta e 5% da margem de contribuição**. É complementar, não muda a escala do negócio.
- Em compensação, é a **receita mais estável por pedido**: 12% a 35% de markup sobre valores de R$ 500 a R$ 3 mil, sem mínimo apertado. Para os perfis D (corporativo) e E (comunidade), a loja pesa mais: na comunidade, é praticamente a única margem.
- A variável mais sensível é a **adoção** (quantos eventos compram), e não o markup: dobrar a adoção rende quase o mesmo que subir o markup de 20% para 40%, sem pressionar o preço.

## 8. Carteira de clientes [PROJEÇÃO]

### 8.1 Exemplo pedido: 100 pequenos, 30 médios, 10 grandes, 5 corporativos

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita bruta/mês | Receita bruta/ano | Margem contrib./mês | % da margem |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 100 | 25,0 | 300 | 45.000 | R$ 40 | R$ 120.000 | R$ 1,44 mi | R$ 8.570 | R$ 102.845 | R$ 1.772 | 1% |
| B — Organizador médio | 30 | 15,0 | 180 | 108.000 | R$ 80 | R$ 612.000 | R$ 7,34 mi | R$ 43.867 | R$ 526.398 | R$ 18.316 | 9% |
| C — Grande produtor | 10 | 8,3 | 100 | 500.000 | R$ 150 | R$ 5,94 mi | R$ 71,25 mi | R$ 355.120 | R$ 4,26 mi | R$ 157.781 | 81% |
| D — Corporativo / congresso | 5 | 1,7 | 20 | 16.000 | R$ 450 | R$ 510.000 | R$ 6,12 mi | R$ 34.332 | R$ 411.986 | R$ 17.947 | 9% |
| **Total** | **145** | **50,0** | **600** | **669.000** | **R$ 140** | **R$ 7,18 mi** | **R$ 86,15 mi** | **R$ 441.889** | **R$ 5,30 mi** | **R$ 195.816** | **100%** |

Os 10 grandes produtores geram 81% da margem. Os 100 pequenos, 1%.

### 8.2 Cenário A — Primeiros clientes

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita bruta/mês | Receita bruta/ano | Margem contrib./mês | % da margem |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 30 | 7,5 | 90 | 13.500 | R$ 40 | R$ 36.000 | R$ 432.000 | R$ 2.571 | R$ 30.853 | R$ 532 | 6% |
| B — Organizador médio | 5 | 2,5 | 30 | 18.000 | R$ 80 | R$ 102.000 | R$ 1,22 mi | R$ 7.311 | R$ 87.733 | R$ 3.053 | 36% |
| D — Corporativo / congresso | 1 | 0,3 | 4 | 3.200 | R$ 450 | R$ 102.000 | R$ 1,22 mi | R$ 6.866 | R$ 82.397 | R$ 3.589 | 42% |
| E — Comunidade / meetup | 15 | 15,0 | 180 | 14.400 | R$ 25 | R$ 9.000 | R$ 108.000 | R$ 1.023 | R$ 12.276 | R$ 48 | 1% |
| F — Festas e casas com promoters | 1 | 1,0 | 12 | 12.000 | R$ 60 | R$ 60.000 | R$ 720.000 | R$ 3.988 | R$ 47.852 | R$ 1.293 | 15% |
| **Total** | **52** | **26,3** | **316** | **61.100** | **R$ 82** | **R$ 309.000** | **R$ 3,71 mi** | **R$ 21.759** | **R$ 261.112** | **R$ 8.516** | **100%** |

### 8.3 Cenário B — Product-market fit

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita bruta/mês | Receita bruta/ano | Margem contrib./mês | % da margem |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 300 | 75,0 | 900 | 135.000 | R$ 40 | R$ 360.000 | R$ 4,32 mi | R$ 25.711 | R$ 308.534 | R$ 5.316 | 3% |
| B — Organizador médio | 60 | 30,0 | 360 | 216.000 | R$ 80 | R$ 1,22 mi | R$ 14,69 mi | R$ 87.733 | R$ 1,05 mi | R$ 36.632 | 20% |
| C — Grande produtor | 5 | 4,2 | 50 | 250.000 | R$ 150 | R$ 2,97 mi | R$ 35,62 mi | R$ 177.560 | R$ 2,13 mi | R$ 78.890 | 43% |
| D — Corporativo / congresso | 10 | 3,3 | 40 | 32.000 | R$ 450 | R$ 1,02 mi | R$ 12,24 mi | R$ 68.664 | R$ 823.973 | R$ 35.894 | 20% |
| E — Comunidade / meetup | 150 | 150,0 | 1.800 | 144.000 | R$ 25 | R$ 90.000 | R$ 1,08 mi | R$ 10.230 | R$ 122.760 | R$ 485 | 0% |
| F — Festas e casas com promoters | 20 | 20,0 | 240 | 240.000 | R$ 60 | R$ 1,20 mi | R$ 14,40 mi | R$ 79.754 | R$ 957.048 | R$ 25.870 | 14% |
| **Total** | **545** | **282,5** | **3.390** | **1.017.000** | **R$ 98** | **R$ 6,86 mi** | **R$ 82,35 mi** | **R$ 449.653** | **R$ 5,40 mi** | **R$ 183.087** | **100%** |

### 8.4 Cenário C — Escala

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita bruta/mês | Receita bruta/ano | Margem contrib./mês | % da margem |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 3.000 | 750,0 | 9.000 | 1.350.000 | R$ 40 | R$ 3,60 mi | R$ 43,20 mi | R$ 257.112 | R$ 3,09 mi | R$ 53.155 | 3% |
| B — Organizador médio | 600 | 300,0 | 3.600 | 2.160.000 | R$ 80 | R$ 12,24 mi | R$ 146,88 mi | R$ 877.331 | R$ 10,53 mi | R$ 366.324 | 18% |
| C — Grande produtor | 60 | 50,0 | 600 | 3.000.000 | R$ 150 | R$ 35,62 mi | R$ 427,50 mi | R$ 2,13 mi | R$ 25,57 mi | R$ 946.685 | 47% |
| D — Corporativo / congresso | 120 | 40,0 | 480 | 384.000 | R$ 450 | R$ 12,24 mi | R$ 146,88 mi | R$ 823.973 | R$ 9,89 mi | R$ 430.725 | 22% |
| E — Comunidade / meetup | 1.500 | 1.500,0 | 18.000 | 1.440.000 | R$ 25 | R$ 900.000 | R$ 10,80 mi | R$ 102.300 | R$ 1,23 mi | R$ 4.850 | 0% |
| F — Festas e casas com promoters | 150 | 150,0 | 1.800 | 1.800.000 | R$ 60 | R$ 9,00 mi | R$ 108,00 mi | R$ 598.155 | R$ 7,18 mi | R$ 194.023 | 10% |
| **Total** | **5.430** | **2.790,0** | **33.480** | **10.134.000** | **R$ 106** | **R$ 73,61 mi** | **R$ 883,26 mi** | **R$ 4,79 mi** | **R$ 57,48 mi** | **R$ 2,00 mi** | **100%** |

### 8.5 Resumo mensal das carteiras

| Cenário | Clientes | Eventos | Inscritos | Ingressos pagos | Ticket médio | GMV | Receita ingressos | Receita loja | Receita bruta | Tributos | Receita líquida | Custo gateway | Outros custos variáveis | Margem contrib. | MC % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Exemplo (100/30/10/5) | 145 | 50 | 55.750 | 51.367 | R$ 140 | R$ 7,18 mi | R$ 435.002 | R$ 6.888 | R$ 441.889 | R$ 38.223 | R$ 403.666 | R$ 196.343 | R$ 11.507 | R$ 195.816 | 44% |
| A. Primeiros clientes | 52 | 26 | 5.092 | 3.762 | R$ 82 | R$ 309.000 | R$ 20.706 | R$ 1.054 | R$ 21.759 | R$ 1.882 | R$ 19.877 | R$ 10.155 | R$ 1.206 | R$ 8.516 | 39% |
| B. Product-market fit | 545 | 282 | 84.750 | 69.958 | R$ 98 | R$ 6,86 mi | R$ 436.628 | R$ 13.025 | R$ 449.653 | R$ 38.895 | R$ 410.758 | R$ 207.391 | R$ 20.280 | R$ 183.087 | 41% |
| C. Escala | 5.430 | 2.790 | 844.500 | 693.700 | R$ 106 | R$ 73,61 mi | R$ 4,65 mi | R$ 138.975 | R$ 4,79 mi | R$ 414.300 | R$ 4,38 mi | R$ 2,18 mi | R$ 198.169 | R$ 2,00 mi | 42% |

## 9. Números mágicos [PROJEÇÃO]

Com o processamento dentro da taxa, **"faturar X" e "ganhar X" ficaram bem diferentes**: no mix Base, o faturamento é 6,49% do GMV e a margem de contribuição é 2,73%. Por isso as metas aparecem das duas formas.

### 9.1 Meta de faturamento (receita bruta), mix do cenário Base

O mix Base (292 clientes, R$ 313.657/mês de faturamento e R$ 132.100/mês de margem) foi escalado proporcionalmente. Fórmula: `fator = meta ÷ receita mensal do Base`; cada métrica = métrica do Base × fator.

| Meta de receita bruta | Clientes | Eventos/mês | Inscritos/mês | Ingressos pagos/mês | Ticket médio | GMV/mês | Margem contrib./mês |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R$ 10 mil/mês | 9 | 5 | 1.684 | 1.411 | R$ 109 | R$ 154.149 | R$ 4.212 |
| R$ 50 mil/mês | 47 | 24 | 8.421 | 7.057 | R$ 109 | R$ 770.747 | R$ 21.058 |
| R$ 100 mil/mês | 93 | 49 | 16.842 | 14.113 | R$ 109 | R$ 1,54 mi | R$ 42.116 |
| R$ 500 mil/mês | 465 | 245 | 84.208 | 70.565 | R$ 109 | R$ 7,71 mi | R$ 210.581 |
| R$ 1 milhão/mês | 931 | 489 | 168.417 | 141.131 | R$ 109 | R$ 15,41 mi | R$ 421.162 |
| R$ 10 milhões/ano | 776 | 408 | 140.347 | 117.609 | R$ 109 | R$ 12,85 mi | R$ 350.968 |

### 9.2 Meta de margem de contribuição, mix do cenário Base

| Meta de margem de contribuição | Clientes | Eventos/mês | Ingressos pagos/mês | GMV/mês | Receita bruta (faturamento)/mês |
| --- | ---: | ---: | ---: | ---: | ---: |
| R$ 10 mil/mês | 22 | 12 | 3.351 | R$ 366.010 | R$ 23.744 |
| R$ 50 mil/mês | 111 | 58 | 16.755 | R$ 1,83 mi | R$ 118.719 |
| R$ 100 mil/mês | 221 | 116 | 33.510 | R$ 3,66 mi | R$ 237.438 |
| R$ 500 mil/mês | 1.105 | 581 | 167.550 | R$ 18,30 mi | R$ 1,19 mi |
| R$ 1 milhão/mês | 2.210 | 1.162 | 335.099 | R$ 36,60 mi | R$ 2,37 mi |
| R$ 10 milhões/ano | 1.842 | 968 | 279.249 | R$ 30,50 mi | R$ 1,98 mi |

### 9.3 Quantos clientes de um único perfil (meta de faturamento)

`Clientes = meta × 12 ÷ receita bruta anual por cliente do perfil`

| Meta (receita bruta) | Só A | Só B | Só C | Só D | Só E | Só F | GMV/mês no mix Base | GMV/mês se a meta fosse de margem de contribuição |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R$ 10 mil/mês | 117 | 7 | 0 | 1 | 147 | 3 | R$ 154.149 | R$ 366.010 |
| R$ 50 mil/mês | 583 | 34 | 1 | 7 | 733 | 13 | R$ 770.747 | R$ 1,83 mi |
| R$ 100 mil/mês | 1.167 | 68 | 3 | 15 | 1.466 | 25 | R$ 1,54 mi | R$ 3,66 mi |
| R$ 500 mil/mês | 5.834 | 342 | 14 | 73 | 7.331 | 125 | R$ 7,71 mi | R$ 18,30 mi |
| R$ 1 milhão/mês | 11.668 | 684 | 28 | 146 | 14.663 | 251 | R$ 15,41 mi | R$ 36,60 mi |
| R$ 10 milhões/ano | 9.723 | 570 | 23 | 121 | 12.219 | 209 | R$ 12,85 mi | R$ 30,50 mi |

**Regra de bolso:** cada real de faturamento exige ~R$ 15 de GMV; cada real de margem de contribuição exige ~R$ 37.

## 10. Recorrência [PROJEÇÃO]

Cliente-padrão [PREMISSA]: 300 inscritos por evento, 85% pagos, ticket R$ 80, 1,5 ingresso por pedido, compra na loja em 25% dos eventos (R$ 1.000 de custo).

| Eventos/ano | GMV/ano | Plano racional | Margem/ano se ficar no Pro | Receita bruta/ano | Margem contrib./ano | Margem/mês | Clientes p/ R$ 100 mil/mês de receita | Meses com venda (PREMISSA) | Peso do maior mês |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | R$ 20.400 | Pro | R$ 619 | R$ 1.481 | R$ 619 | R$ 52 | 810 | 2 de 12 | 50% |
| 4 | R$ 81.600 | Pro | R$ 2.475 | R$ 5.924 | R$ 2.475 | R$ 206 | 203 | 8 de 12 | 12% |
| 12 | R$ 244.800 | Pro | R$ 7.426 | R$ 17.772 | R$ 7.426 | R$ 619 | 68 | 12 de 12 | 8% |
| 24 | R$ 489.600 | Premium | R$ 14.852 | R$ 35.313 | R$ 8.981 | R$ 748 | 34 | 12 de 12 | 8% |

LTV = margem de contribuição anual × vida média, com `vida média = 1 ÷ (1 − retenção anual)`. Retenção **[PREMISSA]**:

| Eventos/ano | Retenção anual 30% (vida 1,4 anos) | Retenção anual 50% (vida 2,0 anos) | Retenção anual 70% (vida 3,3 anos) | Retenção anual 85% (vida 6,7 anos) |
| --- | ---: | ---: | ---: | ---: |
| 1 | R$ 884 | R$ 1.238 | R$ 2.063 | R$ 4.126 |
| 4 | R$ 3.536 | R$ 4.951 | R$ 8.251 | R$ 16.503 |
| 12 | R$ 10.609 | R$ 14.852 | R$ 24.754 | R$ 49.508 |
| 24 | R$ 12.829 | R$ 17.961 | R$ 29.935 | R$ 59.871 |

Leitura:

- **A margem cresce linearmente com a recorrência até o cliente cruzar o equilíbrio do Premium.** De 12 para 24 eventos/ano, a margem sobe só ~21%: ao migrar, a taxa cai 1 p.p. e cada evento Premium custa R$ 250 a mais (P7). Se o custo real do plantão for menor, esse efeito diminui.
- **Clientes necessários:** para R$ 100 mil/mês de faturamento, 810 clientes de 1 evento/ano ou 68 de 12 eventos/ano.
- **Previsibilidade:** 1 evento/ano concentra a receita em ~2 meses (premissa); 12 eventos/ano geram receita todos os meses.
- **Recorrência e retenção se multiplicam:** 12 eventos/ano com retenção de 85% valem ~56 vezes 1 evento/ano com retenção de 30%.

## 11. Concentração de receita [PROJEÇÃO]

Medida pela margem de contribuição, que agora é o número que importa.

| Carteira | Receita bruta/ano | Margem contrib./ano | Margem/mês | Eventos/ano | Inscritos/ano | GMV/ano | Margem % do GMV | Peso do maior cliente (margem) | Clientes = 50% da margem | % não transacional (mensalidade + loja) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.000 pequenos (A) | R$ 1,03 mi | R$ 212.622 | R$ 17.718 | 3.000 | 450.000 | R$ 14,40 mi | 1,48% | 0,1% | 501 | 4% |
| 100 médios (B) | R$ 1,75 mi | R$ 732.649 | R$ 61.054 | 600 | 360.000 | R$ 24,48 mi | 2,99% | 1,0% | 51 | 4% |
| 10 grandes (C) | R$ 4,26 mi | R$ 1,89 mi | R$ 157.781 | 100 | 500.000 | R$ 71,25 mi | 2,66% | 10,0% | 5 | 2% |
| Mix: 400 A + 40 B + 4 C | R$ 2,82 mi | R$ 1,14 mi | R$ 94.621 | 1.480 | 524.000 | R$ 44,05 mi | 2,58% | 16,7% | 3 | 3% |

Trade-offs (sem julgamento de qual é melhor):

| | 1.000 pequenos | 100 médios | 10 grandes | Mix |
| --- | --- | --- | --- | --- |
| Margem | Muito baixa (1,5% do GMV) | Intermediária, a melhor em % do GMV | Maior em reais | Intermediária |
| Sensibilidade a meio de pagamento | Alta: pedidos perto do mínimo, Pix come a margem | Média | Baixa | Média |
| Esforço comercial e de suporte | Muitos clientes, suporte self-service | Moderado | Venda consultiva, plantão | Misto |
| Risco de perder um cliente | Irrelevante | Baixo | Alto: cada um vale 10% | Alto: 3 clientes somam metade da margem |
| Poder de negociação do cliente | Nenhum | Baixo | Alto: pressão por Enterprise | Concentrado nos grandes |
| Volatilidade | Baixa | Média | Alta | Média-alta |

## 12. Unit economics [PROJEÇÃO]

| Perfil | ARPU/mês (bruto) | Margem/mês por cliente | Receita/evento | Margem/inscrito | Take rate bruto | Margem % do GMV | MC % | LTV (margem, ret. 60%) | CAC máx. (LTV/CAC = 3) | CAC máx. (payback 12 meses) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | R$ 86 | R$ 18 | R$ 343 | R$ 0,47 | 7,14% | 1,48% | 21% | R$ 532 | R$ 177 | R$ 213 |
| B | R$ 1.462 | R$ 611 | R$ 2.924 | R$ 2,04 | 7,17% | 2,99% | 42% | R$ 18.316 | R$ 6.105 | R$ 7.326 |
| C | R$ 35.512 | R$ 15.778 | R$ 42.614 | R$ 3,79 | 5,98% | 2,66% | 44% | R$ 473.343 | R$ 157.781 | R$ 189.337 |
| D | R$ 6.866 | R$ 3.589 | R$ 20.599 | R$ 13,46 | 6,73% | 3,52% | 52% | R$ 107.681 | R$ 35.894 | R$ 43.072 |
| E | R$ 68 | R$ 3 | R$ 68 | R$ 0,04 | 11,37% | 0,54% | 5% | R$ 97 | R$ 32 | R$ 39 |
| F | R$ 3.988 | R$ 1.293 | R$ 3.988 | R$ 1,29 | 6,65% | 2,16% | 32% | R$ 38.805 | R$ 12.935 | R$ 15.522 |
| **Base (mix)** | R$ 1.074 | R$ 452 | R$ 2.043 | R$ 2,50 | 6,49% | 2,73% | 42% | R$ 13.572 | R$ 4.524 | R$ 5.429 |

| Indicador | Fórmula | Situação |
| --- | --- | --- |
| ARPU | receita bruta ÷ clientes ÷ meses | Calculado. Agora inflado pelo processamento: use também a margem por cliente |
| Receita por evento | receita bruta ÷ eventos | Calculado |
| Margem por participante | margem de contribuição ÷ inscritos | Calculado |
| Take rate bruto | receita bruta ÷ GMV | Calculado |
| Take rate líquido | margem de contribuição ÷ GMV | Calculado; é o indicador comparável com a versão anterior |
| Margem de contribuição | (receita líquida − custos variáveis) ÷ receita bruta | Calculado sobre as premissas P1–P9 |
| LTV | margem de contribuição anual × 1 ÷ (1 − retenção anual) | **Falta retenção real**; usada P12 = 60% |
| CAC | gasto de marketing e vendas ÷ novos clientes pagantes | **Falta**. A tabela mostra o **CAC máximo aceitável** |
| Payback | CAC ÷ margem de contribuição mensal por cliente | **Falta CAC**. CAC máximo para payback de 12 meses = margem anual por cliente |

Leitura: com os novos preços, **pequenos (A) e comunidades (E) não pagam nenhum custo de aquisição** (CAC máximo de ~R$ 180 e ~R$ 30). Só entram por canal orgânico, indicação ou como funil para a loja. Médios (B, F) sustentam venda ativa barata; D e C, venda consultiva.

## 13. Sensibilidade (sobre o cenário Base) [PROJEÇÃO]

Variação da **receita bruta (faturamento)** anual:

| Variável | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Número de clientes | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| Eventos por cliente | -48,9% | -24,3% | -9,7% | +9,7% | +24,3% | +48,6% |
| Participantes por evento | -47,5% | -23,6% | -9,4% | +9,4% | +23,6% | +47,2% |
| Ticket médio | -45,9% | -23,2% | -9,3% | +9,3% | +23,2% | +46,5% |
| Ingressos por pedido | +0,6% | +0,3% | +0,2% | -0,1% | -0,3% | -0,5% |
| Taxa da plataforma (Pro e Premium) | -44,6% | -22,6% | -9,0% | +9,0% | +22,6% | +45,3% |
| Recorrência (retenção anual → LTV) | -42,9% | -27,3% | -13,0% | +17,6% | +60,0% | +300,0% |
| Custo de processamento GeffinPay (todas as tarifas) | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Participação do cartão no mix | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Adoção da loja | -1,4% | -0,7% | -0,3% | +0,3% | +0,7% | +1,4% |
| Markup da loja | -1,4% | -0,7% | -0,3% | +0,3% | +0,7% | +1,4% |

Variação da **margem de contribuição** anual:

| Variável | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Número de clientes | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| Eventos por cliente | -46,7% | -23,5% | -9,4% | +9,4% | +23,5% | +47,0% |
| Participantes por evento | -45,2% | -23,2% | -9,3% | +9,3% | +23,2% | +46,4% |
| Ticket médio | -57,5% | -30,2% | -12,1% | +12,1% | +30,2% | +60,6% |
| Ingressos por pedido | -17,8% | -8,5% | -2,9% | +2,4% | +5,2% | +8,8% |
| Taxa da plataforma (Pro e Premium) | -92,8% | -47,9% | -19,2% | +19,2% | +47,9% | +96,0% |
| Recorrência (retenção anual → LTV) | -42,9% | -27,3% | -13,0% | +17,6% | +60,0% | +300,0% |
| Custo de processamento GeffinPay (todas as tarifas) | +54,0% | +27,0% | +10,8% | -10,8% | -27,0% | -54,0% |
| Participação do cartão no mix | +29,5% | +14,7% | +5,9% | -5,9% | -14,7% | -29,5% |
| Adoção da loja | -2,6% | -1,3% | -0,5% | +0,5% | +1,3% | +2,6% |
| Markup da loja | -3,0% | -1,5% | -0,6% | +0,6% | +1,5% | +3,0% |

Notas:

- **A margem ficou muito mais sensível ao preço e ao custo do gateway do que a receita.** Como cerca de metade da taxa vai para o GeffinPay, cada 10% na taxa move ~19% da margem, e cada 10% no custo do gateway move ~11%. Na versão anterior, o gateway não afetava a margem.
- **Mix de pagamento:** mais cartão reduz a margem (+10% de participação → −6%). O Pix é o meio mais lucrativo em pedidos acima de ~R$ 50.
- **Ticket médio** agora move a margem mais que proporcionalmente (+10% → +12%): o Pix fixo se dilui em pedidos maiores.
- **Ingressos por pedido:** mais ingressos por pedido baixam levemente o faturamento (menos mínimos), mas melhoram a margem (menos pedidos pagando o Pix). Pedidos com 1 ingresso só (−50%) reduzem a margem em ~18%.
- **Loja:** mesmo com ±50% de adoção ou de markup, a margem varia no máximo 3%.
- **Recorrência** (retenção → LTV) é não linear: subir de 60% para 90% multiplica o LTV por 4.
- **Renegociar o gateway** é a maior alavanca de margem, mas o modelo propõe repassar a redução ao mínimo por pedido (seção 6.4). Se tudo for repassado, a margem não melhora: melhora a competitividade.

## 14. Riscos

Exposição quantificada nos cenários:

| Cenário | GMV/mês | Capital de giro se cartão liquidar em D+30 | Custo gateway/mês (agora da plataforma) | Gateway % da taxa cobrada | Taxa que o Premium deixa de cobrar/mês (líquido da mensalidade) | Tributo extra por faturar o processamento/mês |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | R$ 253.200 | R$ 97.060 | R$ 8.031 | 52% | R$ 777 | R$ 695 |
| 2. Inicial | R$ 1,26 mi | R$ 482.904 | R$ 37.566 | 50% | R$ 7.102 | R$ 3.249 |
| 3. Base | R$ 4,83 mi | R$ 1,85 mi | R$ 141.848 | 49% | R$ 28.039 | R$ 12.270 |
| 4. Crescimento | R$ 14,67 mi | R$ 5,62 mi | R$ 431.165 | 49% | R$ 84.709 | R$ 37.296 |
| 5. Escala | R$ 49,07 mi | R$ 18,81 mi | R$ 1,45 mi | 50% | R$ 280.387 | R$ 125.792 |

Capital de giro: 50% do GMV no cartão, repassado em D+7 e liquidado em D+30 (23 dias financiados). No parcelado liquidado por parcela, o valor é maior. Tributo extra: PIS/COFINS/ISS sobre a parte da taxa que vai para o GeffinPay.

| Risco | Premissa → impacto potencial → indicador |
| --- | --- |
| Custo do gateway dentro da taxa | ~49% da taxa cobrada vai para o GeffinPay → qualquer aumento de tarifa, ou mais cartão no mix, vai direto para a margem → **custo do gateway ÷ taxa cobrada, por mês e por meio de pagamento** |
| Pedidos perto do mínimo | Pedidos até R$ 43,33 deixam R$ 0,50 no Pix, e ~R$ 0,24 depois de tributos → margem some com e-mail e suporte → **% de pedidos abaixo de R$ 43,33; margem por pedido** |
| Compras em grupo de ingresso barato | Argumento de venda do modelo, mas com margem negativa (seção 7.1) → **margem por evento em eventos com ticket < R$ 20** |
| Tributos sobre o processamento | Base de cálculo maior → ~9% da margem → **carga tributária efetiva ÷ margem** |
| Dependência de grandes eventos | C e D somam 60% a 90% da margem nas carteiras com grandes → **% da margem dos 10 maiores clientes** |
| Canibalização pelo Premium | Acima de R$ 39.700/mês o cliente migra → ~R$ 28 mil/mês deixam de ser cobrados no Base → **migrações; margem antes × depois da migração** |
| Entra e sai do Premium mensal | Assinatura só no pico → **assinaturas Premium com duração ≤ 3 meses** |
| Baixa recorrência | 1 evento/ano ≈ R$ 600 de margem/ano → **eventos por cliente/ano; % com 2ª edição na plataforma** |
| Ticket muito baixo | Abaixo de ~R$ 30 perdemos no preço para Doity/e-Inscrição e ganhamos pouco → **distribuição de tickets e de valor de pedido** |
| Taxa pouco competitiva | 6,9% tudo incluso é competitivo a partir de ~R$ 38 → **conversão do checkout por faixa de preço** |
| Capital de giro (D+7 × liquidação) | ~R$ 1,85 mi no Base → **prazo real de liquidação do cartão; saldo financiado** |
| Antecipação | Se a plataforma financia, risco de crédito → **% do GMV antecipado; perdas pós-antecipação** |
| Chargebacks | Perda quando o produtor não tem saldo → **chargeback % do GMV; % não recuperado** |
| Reembolsos até D+7 | Taxa devolvida; se o gateway não for devolvido pelo GeffinPay nem debitado do produtor, a plataforma paga → **% de pedidos reembolsados; quem pagou o gateway** |
| Loja: fornecedor | Atraso ou defeito → mediação, compensação, perda de confiança → **% de pedidos no prazo; reclamações por pedido** |
| Loja: pagamento com saldo | Custo da transferência interna desconhecido → pode consumir o markup → **custo por transferência; % de pedidos pagos com saldo** |
| Loja: baixa adoção | Receita complementar pequena (~3% no Base) → **% de eventos com pedido na loja; valor médio por pedido** |
| Sazonalidade | Eventos concentrados em algumas épocas → **receita mensal × média móvel de 12 meses** |
| Eventos gratuitos | Custo sem receita de ingresso → **custo por conta gratuita; conversão em evento pago ou pedido na loja** |
| Custo de aquisição | A e E não pagam CAC → **CAC por canal e por perfil** |
| Competição e pressão sobre taxas | Grandes negociam Enterprise; o piso é o custo do gateway → **take rate líquido; % do GMV em Enterprise** |

## 15. Modelo consolidado [PROJEÇÃO]

### Mensal

| Cenário | Clientes ativos | Eventos | Inscritos | GMV | Receita bruta | Tributos | Receita líquida | Custos variáveis (inclui gateway) | Margem contrib. (= teto de custo fixo) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 18 | 3.717 | R$ 253.200 | R$ 17.637 | R$ 1.526 | R$ 16.111 | R$ 9.010 | R$ 7.101 |
| 2. Inicial | 96 | 52 | 14.975 | R$ 1,26 mi | R$ 82.161 | R$ 7.107 | R$ 75.054 | R$ 41.129 | R$ 33.926 |
| 3. Base | 292 | 154 | 52.825 | R$ 4,83 mi | R$ 313.657 | R$ 27.131 | R$ 286.526 | R$ 154.425 | R$ 132.100 |
| 4. Crescimento | 937 | 483 | 161.417 | R$ 14,67 mi | R$ 952.804 | R$ 82.418 | R$ 870.387 | R$ 469.578 | R$ 400.808 |
| 5. Escala | 3.620 | 1.860 | 563.000 | R$ 49,07 mi | R$ 3,19 mi | R$ 276.200 | R$ 2,92 mi | R$ 1,59 mi | R$ 1,33 mi |

### Anual

| Cenário | Clientes | Eventos | Inscritos | GMV | Receita bruta | Custos (tributos + variáveis) | Margem contrib. | MC % | Margem % do GMV | % mensalidade | % antecipação | % loja |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 214 | 44.600 | R$ 3,04 mi | R$ 211.642 | R$ 126.428 | R$ 85.214 | 40% | 2,80% | 5% | 2% | 5% |
| 2. Inicial | 96 | 624 | 179.700 | R$ 15,12 mi | R$ 985.936 | R$ 578.829 | R$ 407.107 | 41% | 2,69% | 3% | 2% | 3% |
| 3. Base | 292 | 1.842 | 633.900 | R$ 58,02 mi | R$ 3,76 mi | R$ 2,18 mi | R$ 1,59 mi | 42% | 2,73% | 3% | 2% | 3% |
| 4. Crescimento | 937 | 5.800 | 1.937.000 | R$ 176,08 mi | R$ 11,43 mi | R$ 6,62 mi | R$ 4,81 mi | 42% | 2,73% | 3% | 2% | 3% |
| 5. Escala | 3.620 | 22.320 | 6.756.000 | R$ 588,84 mi | R$ 38,32 mi | R$ 22,35 mi | R$ 15,97 mi | 42% | 2,71% | 3% | 2% | 3% |

Resultado operacional = margem de contribuição − custos fixos. Como os custos fixos não foram informados, a última coluna da tabela mensal é o **máximo de custo fixo que cada cenário cobre**. Exemplo: uma estrutura fixa de R$ 150 mil/mês, que na versão anterior se pagava no cenário Base, agora exige um pouco mais que o Base (margem de R$ 132.100/mês).

## 16. Conclusão

### O que precisa acontecer em cada estágio (meta de faturamento, mix do cenário Base)

| Meta (receita bruta) | Clientes (mix Base) | …dos quais grandes + corporativos | Eventos/mês | Ingressos pagos/mês | GMV/mês | …dos quais receita da loja/mês | Margem contrib./mês |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R$ 10 mil/mês | 9 | 0 | 5 | 1.411 | R$ 154.149 | R$ 285 | R$ 4.212 |
| R$ 50 mil/mês | 47 | 2 | 24 | 7.057 | R$ 770.747 | R$ 1.424 | R$ 21.058 |
| R$ 100 mil/mês | 93 | 4 | 49 | 14.113 | R$ 1,54 mi | R$ 2.849 | R$ 42.116 |
| R$ 500 mil/mês | 465 | 19 | 245 | 70.565 | R$ 7,71 mi | R$ 14.243 | R$ 210.581 |
| R$ 1 milhão/mês | 931 | 38 | 489 | 141.131 | R$ 15,41 mi | R$ 28.487 | R$ 421.162 |

| Meta de faturamento | O que precisa ser verdade |
| --- | --- |
| R$ 10 mil/mês | ~R$ 155 mil de GMV/mês e ~9 clientes do mix (ou 7 médios, ou 1 corporativo). Margem de ~R$ 4 mil: ainda não paga uma equipe. Fase de provar o produto |
| R$ 50 mil/mês | ~R$ 770 mil de GMV/mês, ~47 clientes com 1 a 2 grandes/corporativos. Recorrência comprovada (2ª edição na plataforma) |
| R$ 100 mil/mês | ~R$ 1,5 mi de GMV/mês, ~93 clientes, ~50 eventos/mês. Canal de aquisição repetível para médios; mix de pagamento controlado |
| R$ 500 mil/mês | ~R$ 7,7 mi de GMV/mês, ~465 clientes, ~19 grandes/corporativos. Venda consultiva, Enterprise definido, capital de giro resolvido, renegociação do gateway em curso |
| R$ 1 milhão/mês | ~R$ 15 mi de GMV/mês, ~140 mil ingressos pagos/mês (~2,5% dos ingressos que a Sympla declara vender, 190 mil/dia [REF]), ~930 clientes. Margem de ~R$ 420 mil/mês |

Se a meta for de **margem** e não de faturamento, os números sobem ~2,4 vezes (seção 9.2): R$ 100 mil/mês de margem exigem ~R$ 3,7 mi de GMV/mês e ~220 clientes.

### Respostas

1. **Principal variável:** continua sendo o **GMV** (ingressos pagos × ticket). A novidade é que a **margem** agora depende também do **custo do gateway e do mix de pagamento**, que ficam com cerca de metade da taxa. Pedidos pequenos e o uso de cartão reduzem a margem.
2. **Quantidade de clientes ou volume por cliente:** **volume por cliente**, e agora ainda mais. A mudança de preço tirou 64% da margem do pequeno organizador e aumentou a do corporativo. Um grande produtor equivale a ~890 pequenos em margem.
3. **Recorrência:** muda muito. De 1 para 12 eventos/ano, a margem por cliente sobe 12×. O freio continua sendo o Premium (acima de R$ 39.700/mês).
4. **Combinação:** até R$ 10 mil/mês de faturamento, alguns médios bastam. De R$ 50 a R$ 100 mil, médios (B, F) são a base e 2 a 4 grandes/corporativos fazem a diferença. Em escala, grandes e corporativos respondem por ~70% da margem, médios por ~28% e pequenos + comunidades por ~2%. A loja soma ~5% da margem em qualquer escala.
5. **Premissas a validar antes de confiar nas projeções:**
   - **mix real de meios de pagamento e ingressos por pedido** (agora definem a margem);
   - distribuição de ticket, tamanho de evento e % de pagantes por perfil;
   - eventos por cliente/ano e retenção (2ª edição na plataforma);
   - migração para o Premium e uso sazonal do plano mensal;
   - tratamento tributário da taxa com processamento incluso;
   - prazo de liquidação do cartão e quem financia repasse D+7 e antecipação;
   - quem paga o gateway nos reembolsos; custo da transferência interna;
   - adoção da loja, valor médio por pedido e markup aceito pelos produtores;
   - custos reais de e-mail, IA, suporte e plantão;
   - CAC por canal e por perfil; conversão do checkout por faixa de preço;
   - custos fixos.
6. **Métricas desde o MVP:**
   - **GMV**, **faturamento** e **margem de contribuição** mensais; **take rate bruto e líquido**;
   - **custo do gateway ÷ taxa cobrada**, por meio de pagamento; **% de pedidos no mínimo**;
   - **ingressos por pedido** e **valor médio do pedido**;
   - **ticket médio** e **% de inscrições pagas**;
   - **eventos por cliente** e **% de clientes com 2ª edição** (por coorte);
   - **margem por cliente** e **concentração** (top 1, top 10);
   - **migrações para o Premium** e margem antes × depois;
   - **loja:** % de eventos com pedido, valor médio, markup médio, prazo cumprido pelo fornecedor, reclamações;
   - **reembolso D+7**, **chargeback**, **% do GMV antecipado**;
   - **custo variável por evento e por inscrito**, separado entre gratuitos e pagos;
   - **CAC e payback por perfil**; **conversão de contas gratuitas** em evento pago ou pedido na loja.
