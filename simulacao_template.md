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

{{t_versoes}}

**Leitura:** o faturamento sobe {{d_base_bruta}} porque agora inclui o processamento, mas cerca de metade da taxa cobrada volta para o GeffinPay. A **margem de contribuição cai {{d_base_margem}}**, e a loja recupera só uma parte disso. O que sobra por real vendido caiu de ~3,1% para ~2,7% do GMV. Por perfil, a mudança redistribui a margem: os pequenos pioram muito e os corporativos melhoram.

{{t_versoes_perfil}}

Para o comprador, o novo preço é mais barato que o antigo em qualquer pagamento no cartão. No Pix, é mais barato entre ~R$ 30 e ~R$ 125 e mais caro fora dessa faixa (ingresso barato avulso e ingressos caros):

{{t_comprador}}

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
| P9 | Mix de pagamento | {{mix}} | **Agora define a margem**: o gateway saiu do comprador e entrou no custo da plataforma |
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
4. **O Premium continua sendo desconto por volume.** Com o equilíbrio em {{prem_be_anual}}/mês, quem passa desse ponto migra e passa a pagar menos. A perda agora é menor que na versão anterior (1 p.p. em vez de 2 p.p.), mas os clientes Premium também custam mais para operar (P7). Abaixo de {{min_prem}} por pedido, o Premium não dá desconto nenhum, porque o mínimo é o mesmo.
5. **Continua possível "entrar e sair" do Premium mensal.** O equilíbrio do mensal é {{prem_be_mensal}} num mês. Um congresso com R$ 300 mil vendidos em 2 meses paga R$ 994 de mensalidade e economiza R$ 3.000 de taxa. No anual, o equilíbrio é {{prem_be_ano}} por ano.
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

O Pro cobra o mínimo em pedidos até **{{min_pro}}**; o Premium, até **{{min_prem}}**. A fórmula sugerida no pedido ("preço × taxa + taxa fixa") não é a do modelo: é **o maior** entre percentual e mínimo, calculado **por pedido**, e o processamento agora sai da taxa.

### 2.2 Economia por pedido (taxa repassada)

{{t_pedido}}

A última coluna é o que a versão anterior deixava na plataforma pelo mesmo pedido (o processamento era do comprador). **Só em pedidos muito baratos e avulsos a nova regra rende mais**; na faixa de R$ 40 a R$ 100 ela rende 35% a 75% menos por pedido.

### 2.3 Respostas

| Pergunta | Resposta |
| --- | --- |
| Taxa efetiva cobrada | 6,9% do pedido a partir de {{min_pro}}; abaixo disso, R$ 2,99 fixos (29,9% num pedido de R$ 10). Premium: 5,9% a partir de {{min_prem}} + mensalidade diluída |
| Taxa efetiva que fica com a plataforma | Depois do gateway, 1,2% a 4,5% do pedido no mix de pagamento em pedidos a partir de R$ 40; 12% no pedido avulso de R$ 10 (tabela acima) |
| Valor mínimo | Sim: R$ 2,99 **por pedido**, nos dois planos |
| Valor máximo | Não há teto. O teto prático é o Premium ou o Enterprise |
| Gratuitos × pagos | Gratuito não paga taxa. Pode comprar na loja |
| Pequenos × grandes | Mesma taxa; acima de {{prem_be_anual}}/mês o Premium sai mais barato para o produtor |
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

{{t_perfis}}

Uso da loja por perfil [PREMISSA]:

{{t_perfis_loja}}

Plano que cada perfil escolheria e o efeito na margem da plataforma:

{{t_perfis_plano}}

Leitura: um grande produtor (C) no Premium gera a margem de ~890 pequenos organizadores. Ao migrar do Pro para o Premium, ele reduz a margem em ~25% (1 p.p. de taxa + custo de operação Premium). O pequeno organizador (A) deixa só ~R$ 213/ano de margem, e a comunidade (E) praticamente nada: o mínimo de R$ 2,99 cobre o Pix com R$ 0,50 de sobra, e o resto some em e-mails e suporte.

## 4. Cenários de volume [PROJEÇÃO]

Clientes por perfil em cada cenário (os mesmos da versão anterior, para comparar):

{{t_cenarios_mix}}

### Anual

{{t_cenarios_ano}}

### Mensal (anual ÷ 12)

{{t_cenarios_mes}}

Fórmulas na seção 2.1. "Outros custos variáveis" = inscritos × R$ 0,05 + eventos × (R$ 10 ou R$ 250) + 0,05% × GMV + funding da antecipação + custo da loja. **A margem de contribuição (~42%) não é lucro**: dela saem os custos fixos, que não foram informados. Ela caiu de ~85% porque o gateway entrou no custo; o número comparável entre as versões é a margem em reais ou em % do GMV.

## 5. Receita por quantidade de ingressos pagos

Ticket médio de R$ 80 e 1,5 ingresso por pedido **[PREMISSA]** (pedido de R$ 120). A coluna Premium supõe **um único cliente vendendo esse volume em um mês**.

{{t_inscritos}}

A partir de ~1.000 ingressos/mês a R$ 80 (R$ 80 mil de GMV) o Premium já é melhor para o produtor, e a margem da plataforma com esse cliente cai 14% a 29%.

## 6. Receita por ticket médio × volume (Pro, 1,5 ingresso por pedido)

**Taxa cobrada** (faturamento, antes de gateway, reembolsos e tributos):

{{t_matriz}}

**Margem depois do gateway** (o que fica com a plataforma, antes de reembolsos, tributos e outros custos):

{{t_matriz_liq}}

Leitura:

- Até {{min_pro}} por pedido (aqui, tickets até ~R$ 29), a taxa é fixa e a margem por pedido é de R$ 0,50 a R$ 1,98, conforme o meio de pagamento.
- **A faixa de R$ 20 a R$ 50 é a pior para a plataforma**: o take rate líquido fica em ~2,7%, contra 4,9% na versão anterior.
- Acima de R$ 200, o take rate líquido se aproxima de 4,2% a 4,6%, porque o Pix fixo de R$ 2,49 se dilui. Mesmo assim, fica abaixo dos 4,9% da versão anterior.
- **A receita ainda é quase proporcional ao GMV**, mas agora a margem depende muito do mix de pagamento e do ticket.

## 7. Tipos de evento [PROJEÇÃO]

### 7.1 Ingressos

100% dos inscritos pagantes. Ingressos por pedido informados em cada linha [PREMISSA]. Premium mostrado só quando é mais barato para o produtor (1 mês de plano mensal, R$ 497). O custo do gateway agora é da plataforma.

{{t_eventos}}

Leitura:

- **Meetup de R$ 10 avulso** paga o mínimo (29,2% do GMV). É a maior margem proporcional, mas também o preço mais alto para o comprador (R$ 12,99, contra R$ 11,00 na Doity).
- **Meetup de R$ 10 em grupos de 4** é o argumento de venda do modelo (R$ 10,75 por pessoa), mas **dá margem negativa**: R$ 2,99 por pedido menos o gateway não cobre R$ 0,05 por inscrito e R$ 10 por evento. Dá para aceitar como aquisição, não como receita.
- **Conferência, congresso e grande evento** têm as melhores margens em % do GMV (3,3% a 3,9% no Pro). O Premium reduz a margem desses eventos em 23% a 25%.

### 7.2 Loja de papelaria e personalizados

Exemplos do modelo (seção 8.14), com a margem no mix de pagamento e depois de tributos e mediação:

{{t_loja_ex}}

Receita mensal da loja no cenário Base, conforme adoção e markup médio [PROJEÇÃO]:

{{t_loja_mat}}

Leitura:

- A loja rende ~{{loja_mes_base}}/mês no Base: **{{loja_share_base}} da receita bruta e {{loja_margem_share}} da margem de contribuição**. É complementar, não muda a escala do negócio.
- Em compensação, é a **receita mais estável por pedido**: 12% a 35% de markup sobre valores de R$ 500 a R$ 3 mil, sem mínimo apertado. Para os perfis D (corporativo) e E (comunidade), a loja pesa mais: na comunidade, é praticamente a única margem.
- A variável mais sensível é a **adoção** (quantos eventos compram), e não o markup: dobrar a adoção rende quase o mesmo que subir o markup de 20% para 40%, sem pressionar o preço.

## 8. Carteira de clientes [PROJEÇÃO]

### 8.1 Exemplo pedido: 100 pequenos, 30 médios, 10 grandes, 5 corporativos

{{t_carteira_0}}

Os 10 grandes produtores geram {{ex_c_share}} da margem. Os 100 pequenos, {{ex_a_share}}.

### 8.2 Cenário A — Primeiros clientes

{{t_carteira_1}}

### 8.3 Cenário B — Product-market fit

{{t_carteira_2}}

### 8.4 Cenário C — Escala

{{t_carteira_3}}

### 8.5 Resumo mensal das carteiras

{{t_carteiras_resumo}}

## 9. Números mágicos [PROJEÇÃO]

Com o processamento dentro da taxa, **"faturar X" e "ganhar X" ficaram bem diferentes**: no mix Base, o faturamento é {{base_take}} do GMV e a margem de contribuição é {{base_take_liq}}. Por isso as metas aparecem das duas formas.

### 9.1 Meta de faturamento (receita bruta), mix do cenário Base

O mix Base ({{base_clientes}} clientes, {{base_bruta_mes}}/mês de faturamento e {{base_margem_mes}}/mês de margem) foi escalado proporcionalmente. Fórmula: `fator = meta ÷ receita mensal do Base`; cada métrica = métrica do Base × fator.

{{t_magicos}}

### 9.2 Meta de margem de contribuição, mix do cenário Base

{{t_magicos_margem}}

### 9.3 Quantos clientes de um único perfil (meta de faturamento)

`Clientes = meta × 12 ÷ receita bruta anual por cliente do perfil`

{{t_magicos_perfil}}

**Regra de bolso:** cada real de faturamento exige ~R$ {{base_mult}} de GMV; cada real de margem de contribuição exige ~R$ {{base_mult_m}}.

## 10. Recorrência [PROJEÇÃO]

Cliente-padrão [PREMISSA]: 300 inscritos por evento, 85% pagos, ticket R$ 80, 1,5 ingresso por pedido, compra na loja em 25% dos eventos (R$ 1.000 de custo).

{{t_rec}}

LTV = margem de contribuição anual × vida média, com `vida média = 1 ÷ (1 − retenção anual)`. Retenção **[PREMISSA]**:

{{t_ltv}}

Leitura:

- **A margem cresce linearmente com a recorrência até o cliente cruzar o equilíbrio do Premium.** De 12 para 24 eventos/ano, a margem sobe só ~21%: ao migrar, a taxa cai 1 p.p. e cada evento Premium custa R$ 250 a mais (P7). Se o custo real do plantão for menor, esse efeito diminui.
- **Clientes necessários:** para R$ 100 mil/mês de faturamento, 810 clientes de 1 evento/ano ou 68 de 12 eventos/ano.
- **Previsibilidade:** 1 evento/ano concentra a receita em ~2 meses (premissa); 12 eventos/ano geram receita todos os meses.
- **Recorrência e retenção se multiplicam:** 12 eventos/ano com retenção de 85% valem ~56 vezes 1 evento/ano com retenção de 30%.

## 11. Concentração de receita [PROJEÇÃO]

Medida pela margem de contribuição, que agora é o número que importa.

{{t_conc}}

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

{{t_unit}}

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

{{t_sens_r}}

Variação da **margem de contribuição** anual:

{{t_sens_m}}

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

{{t_riscos_q}}

Capital de giro: 50% do GMV no cartão, repassado em D+7 e liquidado em D+30 (23 dias financiados). No parcelado liquidado por parcela, o valor é maior. Tributo extra: PIS/COFINS/ISS sobre a parte da taxa que vai para o GeffinPay.

| Risco | Premissa → impacto potencial → indicador |
| --- | --- |
| Custo do gateway dentro da taxa | ~49% da taxa cobrada vai para o GeffinPay → qualquer aumento de tarifa, ou mais cartão no mix, vai direto para a margem → **custo do gateway ÷ taxa cobrada, por mês e por meio de pagamento** |
| Pedidos perto do mínimo | Pedidos até {{min_pro}} deixam R$ 0,50 no Pix, e ~R$ 0,24 depois de tributos → margem some com e-mail e suporte → **% de pedidos abaixo de {{min_pro}}; margem por pedido** |
| Compras em grupo de ingresso barato | Argumento de venda do modelo, mas com margem negativa (seção 7.1) → **margem por evento em eventos com ticket < R$ 20** |
| Tributos sobre o processamento | Base de cálculo maior → ~9% da margem → **carga tributária efetiva ÷ margem** |
| Dependência de grandes eventos | C e D somam 60% a 90% da margem nas carteiras com grandes → **% da margem dos 10 maiores clientes** |
| Canibalização pelo Premium | Acima de {{prem_be_anual}}/mês o cliente migra → ~R$ 28 mil/mês deixam de ser cobrados no Base → **migrações; margem antes × depois da migração** |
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

{{t_final_m}}

### Anual

{{t_final_a}}

Resultado operacional = margem de contribuição − custos fixos. Como os custos fixos não foram informados, a última coluna da tabela mensal é o **máximo de custo fixo que cada cenário cobre**. Exemplo: uma estrutura fixa de R$ 150 mil/mês, que na versão anterior se pagava no cenário Base, agora exige um pouco mais que o Base (margem de {{base_margem_mes}}/mês).

## 16. Conclusão

### O que precisa acontecer em cada estágio (meta de faturamento, mix do cenário Base)

{{t_estagios}}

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
3. **Recorrência:** muda muito. De 1 para 12 eventos/ano, a margem por cliente sobe 12×. O freio continua sendo o Premium (acima de {{prem_be_anual}}/mês).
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
