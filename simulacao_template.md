# Simulações financeiras — plataforma de eventos e ingressos

27/set/2026 · Base: "Modelo de negócios — plataforma de eventos e ingressos.md" (o **modelo**) e "Análise competitiva — plataformas de eventos e ingressos (BR).md"

> **Como ler este documento.** Todo número tem uma origem marcada:
> - **[MODELO]** — definido no documento de modelo de negócios (preço, taxas, prazos). Não foi alterado.
> - **[REF]** — número público citado na análise competitiva.
> - **[PREMISSA]** — valor criado aqui para permitir o cálculo, porque o modelo não informa. Todas estão reunidas na seção 0 e podem ser alteradas.
> - **[PROJEÇÃO]** — resultado de cálculo sobre modelo + premissas. Não é previsão.
>
> As tabelas são geradas por `simulacao_financeira.py` (mesma pasta). Para mudar uma premissa, edite `P` ou `PERFIS` no topo do script e rode `python3 simulacao_financeira.py`: todas as tabelas são recalculadas de forma consistente. Os comentários em texto corrido refletem as premissas desta versão.

## 0. Premissas usadas (editáveis)

| # | Premissa | Valor | Por que foi necessária |
| --- | --- | ---: | --- |
| P1 | Ingressos reembolsados até D+7 (taxa de serviço devolvida) | 3% dos ingressos pagos | O modelo devolve a taxa no arrependimento, mas não estima o volume |
| P2 | GMV antecipado para D+1 | 10% do GMV | O modelo cobra antecipação, mas não estima adesão |
| P3 | Custo de funding da antecipação | 0,2% do valor antecipado (~1% a.m. por 6 dias) | O modelo não diz quem financia a antecipação (plataforma ou GeffinPay) |
| P4 | Tributos sobre receita (PIS 0,65% + COFINS 3% + ISS 5%) | 8,65% da receita bruta | O modelo não menciona regime tributário. IRPJ/CSLL ficam abaixo da margem de contribuição. Validar com contador |
| P5 | Custo por inscrito (e-mails transacionais e lembretes, QR, armazenamento) | R$ 0,05 | O modelo lista o custo, sem valor |
| P6 | Custo por evento Grátis/Pro (suporte por chat, IA) | R$ 10 | Idem |
| P7 | Custo por evento Premium (plantão no dia, IA ilimitada, leads) | R$ 250 | Idem |
| P8 | Perda com chargeback não recuperada do produtor | 0,05% do GMV | O modelo debita do produtor; a perda é o que sobra quando ele não tem saldo |
| P9 | Ingressos por pedido; mix Pix 50% / cartão à vista 35% / parcelado 15% | 1,5; 50/35/15 | Só para estimar o processamento pago pelo comprador. **Não afeta a receita da plataforma** |
| P10 | Retenção anual de clientes (usada em LTV) | 60% no caso base; tabelas com 30% a 85% | O modelo não tem dado de retenção |
| P11 | Perfis de clientes e cenários (seções 3 e 4) | ver tabelas | O modelo define segmentos, não volumes |
| P12 | Sem sazonalidade: valores mensais = anual ÷ 12 | — | Simplificação; ver risco de sazonalidade na seção 14 |
| P13 | Cliente escolhe o plano que sai mais barato para ele (Premium anual se economizar) | — | O modelo apresenta o ponto de equilíbrio; supomos que o produtor o calcule |
| P14 | Upsell, Enterprise e receita de float não entram no cálculo | — | Sem dados no modelo |

**Não usados por falta de dado (e não inventados):** custos fixos (equipe, infraestrutura, desenvolvimento, marketing), CAC, churn real, taxa de conversão do checkout. Onde eles são necessários, o documento mostra a fórmula e o dado que falta.

## 1. O modelo de negócio atual

### 1.1 Premissas extraídas [MODELO]

| Pergunta | Resposta no modelo |
| --- | --- |
| Quem paga | O **comprador** (se o produtor repassar a taxa) ou o **produtor** (se absorver). Decisão do produtor, por evento. A mensalidade Premium é sempre do produtor |
| Pelo que paga | Taxa de serviço sobre cada ingresso pago e cada item de upsell; mensalidade Premium (white label, assentos, leads, IA ilimitada, taxa menor); antecipação D+1 |
| Quando paga | No momento da compra; a plataforma recebe sua parte via split no **D+7**. A mensalidade Premium é mensal (plano anual ou mensal) |
| Unidade de cobrança | **Ingresso pago** (taxa de serviço); **pedido** (processamento, repassado ao custo); **mês** (Premium); **valor antecipado** (antecipação) |
| Taxa percentual | Pro 4,9%; Premium 2,9%; Enterprise negociada |
| Taxa fixa | **Não há taxa fixa da plataforma.** Há um **mínimo** de R$ 0,99 por ingresso no Pro. As taxas fixas de R$ 2,49 (Pix/boleto) e R$ 0,49 (cartão) são do GeffinPay, repassadas sem margem |
| Mensalidade | Pro: não. Premium: R$ 497/mês (anual) ou R$ 597/mês (mensal). Enterprise: sob consulta |
| Serviços adicionais | Antecipação para D+1 (1,99% Pro, 1,49% Premium). Recursos Premium estão dentro da mensalidade. Não há serviços avulsos pagos |
| Receitas recorrentes | Mensalidade Premium (e Enterprise, se houver) |
| Receitas transacionais | Taxa de serviço (principal); antecipação |
| Receitas financeiras | Antecipação (é um serviço financeiro). **Não há receita de float prevista**: o saldo em trânsito fica no GeffinPay |
| Custos diretamente ligados à transação | Processamento GeffinPay — **repassado ao custo, não é custo da plataforma**; taxa de serviço devolvida em reembolso até D+7; chargeback sem saldo do produtor; funding da antecipação (se for da plataforma) |
| Custos variáveis | Listados sem valor: e-mail, IA, armazenamento do CFP, suporte no dia do evento, taxa devolvida em reembolso |
| Custos fixos | **Não informados** |

### 1.2 Inconsistências e lacunas encontradas (antes dos cálculos)

1. **O Premium não é "a segunda maior receita": é um desconto por volume.** Pela própria regra do modelo, o produtor só ganha em migrar quando vende mais de {{prem_be_anual}}/mês, e acima desse ponto a plataforma passa a receber **menos** dele. Nas simulações, os clientes que migram deixam de pagar cerca de um quarto da receita que pagariam no Pro (seção 14). O Premium só aumenta receita quando alguém abaixo do equilíbrio assina por causa do white label, dos assentos ou dos leads.
2. **O Premium permite "entrar e sair".** O equilíbrio do plano mensal é {{prem_be_mensal}} num mês. Um congresso com R$ 300 mil em vendas concentradas em 2 meses pode assinar o mensal por 2 meses (R$ 1.194) e pagar 2,9% em vez de 4,9%, economizando cerca de R$ 4.800. Nada no modelo impede isso. Nas simulações, supomos o plano anual (premissa P13), que é o caso mais favorável à plataforma.
3. **O equilíbrio anual do Premium é {{prem_be_ano}} de GMV por ano**, não por mês. Produtores sazonais que vendem esse volume em poucos meses também têm incentivo a migrar.
4. **Repasse em D+7 no cartão × liquidação do GeffinPay (o modelo já sinaliza na seção 12).** Se o cartão liquidar em D+30 (ou por parcela no 2x–6x), a plataforma financia a diferença. Isso não é custo de P&L, mas é **capital de giro**, e cresce com o GMV (seção 14).
5. **A antecipação é tratada como "margem alta, risco baixo", mas não está definido quem a financia.** Se for a plataforma, ela assume risco de crédito (cancelamento de evento, chargeback) e precisa de caixa. 1,99% por 6 dias equivale a ~10% ao mês: é caro para o produtor e pode ter baixa adesão.
6. **Tributos não aparecem no modelo.** Sobre receita de serviço incidem pelo menos PIS, COFINS e ISS (premissa P4: 8,65%). O cálculo da taxa de serviço também deveria considerar se ela é faturada em nome da plataforma (nota fiscal de serviço) com o GMV transitando por split.
7. **A fórmula sugerida no pedido ("preço × taxa + taxa fixa") não é a do modelo.** A fórmula correta está na seção 2.1: é **o maior** entre percentual e mínimo, e não uma soma.
8. **Enterprise não tem parâmetros.** Grandes produtores foram modelados no Premium; se o Enterprise negociar abaixo de 2,9%, a receita dos perfis C e D cai proporcionalmente.
9. **Custos fixos, CAC e retenção não existem no modelo.** Sem eles não é possível calcular lucro, payback ou LTV com números reais. A seção 12 mostra fórmulas e valores máximos aceitáveis.
10. **Eventos gratuitos têm custo e nenhuma receita.** O plano Grátis é generoso (2 mil e-mails/mês, CFP, certificados, IA). Isso é coerente com a estratégia de funil, mas o custo precisa ser medido por conta.

## 2. Análise da precificação

### 2.1 Fórmulas [MODELO]

```
Receita Pro por ingresso      = max(preço × 4,9% ; R$ 0,99)
Receita Premium por ingresso  = preço × 2,9%            (+ R$ 497 por cliente/mês)
Receita de antecipação        = valor antecipado × 1,99% (Pro) ou 1,49% (Premium)
Processamento GeffinPay       = repassado ao custo → receita zero, custo zero para a plataforma

Receita bruta = Σ taxa de serviço × (1 − reembolsos) + mensalidades + antecipação
Receita líquida = receita bruta − tributos
Margem de contribuição = receita líquida − custos variáveis
```

O mínimo de R$ 0,99 só atua abaixo de **{{min_breakeven}}** (R$ 0,99 ÷ 4,9%).

### 2.2 Taxa efetiva por ingresso

{{t_taxa_efetiva}}

### 2.3 Respostas

| Pergunta | Resposta |
| --- | --- |
| Taxa efetiva por ingresso | Pro: 4,9% a partir de {{min_breakeven}}; abaixo disso, o mínimo eleva a taxa (9,9% em R$ 10, 19,8% em R$ 5). Premium: 2,9% + mensalidade diluída |
| Valor mínimo | Sim: R$ 0,99 por ingresso no Pro. Não há no Premium |
| Valor máximo | **Não há teto.** Um ingresso de R$ 1.000 paga R$ 49 no Pro. O teto na prática é o Premium (que o produtor escolhe) |
| Gratuitos × pagos | Gratuito não paga nada, em nenhum plano |
| Pequenos × grandes | Mesma taxa por ingresso; grandes migram para o Premium acima de {{prem_be_anual}}/mês e passam a pagar menos |
| Ocasionais × recorrentes | O preço não diferencia. A diferença aparece só pelo volume (Premium). Não há desconto por fidelidade |
| Planos | Sim: Grátis, Pro, Premium e Enterprise |
| Serviços adicionais | Antecipação. Recursos avançados estão dentro do Premium, não vendidos avulsos |
| Impacto no organizador (se absorver) | Perde 4,9% + processamento (2,5% a 12% do GMV conforme o ticket e o meio de pagamento, seção 7) |
| Impacto no participante (se repassada) | Paga 4,9% + processamento. Ex.: ingresso de R$ 80 no Pix sai por {{pix_80}} |
| Quem absorve | O produtor escolhe. Em AC, RR, ES, RJ e Fortaleza a lei pode obrigá-lo a absorver |
| Ticket necessário para gerar receita | Receita = ingressos × max(4,9% × ticket; R$ 0,99). Ex.: R$ 10 mil/mês exigem 10.101 ingressos até {{min_breakeven}}, 4.082 a R$ 50, 2.041 a R$ 100 ou 408 a R$ 500 (antes de reembolsos) |

## 3. Perfis de clientes [PREMISSA P11]

Referências públicas para calibrar [REF]: a Doity declara R$ 350 mi em vendas, 25 mi de inscrições e 300 mil eventos — cerca de **83 inscrições por evento e R$ 14 por inscrição** (incluindo gratuitas). A e-Inscrição declara 7,8 mi de inscrições em 117 mil eventos — cerca de **67 por evento**. Ou seja, o evento típico do mercado é pequeno; os perfis abaixo têm médias maiores e precisam ser validados.

- **A — Pequeno organizador:** independentes, eventos locais, 3/ano.
- **B — Organizador médio:** empresas, comunidades estruturadas, instituições, 6/ano.
- **C — Grande produtor:** milhares de pessoas, 10 eventos/ano, ticket médio/alto.
- **D — Corporativo/congresso:** conferências e treinamentos, ticket alto; 15% de cortesias (palestrantes, patrocinadores, staff).
- **E — Comunidade/meetup:** mensal, 70% gratuito. Receita quase nula; importa como funil.
- **F — Festas e casas com promoters:** mensal, 100% pago, ticket R$ 60. Segmento citado no modelo (promoters via split).

{{t_perfis}}

Plano que cada perfil escolheria e quanto isso custa à plataforma:

{{t_perfis_plano}}

Leitura: um único grande produtor (C) no Pro geraria mais receita que ~490 pequenos organizadores; mesmo no Premium, equivale a ~300. Ao migrar para o Premium, ele reduz a receita em ~38%.

## 4. Cenários de volume [PROJEÇÃO]

Clientes por perfil em cada cenário:

{{t_cenarios_mix}}

### Anual

{{t_cenarios_ano}}

### Mensal (anual ÷ 12)

{{t_cenarios_mes}}

Fórmulas: GMV = ingressos pagos × ticket; receita bruta pela seção 2.1; tributos = 8,65% × bruta; custos variáveis = inscritos × R$ 0,05 + eventos × (R$ 10 ou R$ 250) + 0,05% × GMV + funding da antecipação. **A margem de contribuição de ~85% não é lucro**: dela saem os custos fixos, que não foram informados.

## 5. Receita por quantidade de ingressos pagos

Ticket médio de R$ 80 **[PREMISSA]**, próximo do médio dos perfis A, B e F. A coluna Premium supõe **um único cliente vendendo esse volume em um mês**, para mostrar a partir de onde ele migra.

{{t_inscritos}}

A partir de ~500 ingressos/mês a R$ 80 (R$ 40 mil de GMV) o Premium já sai mais barato para o produtor (−15% de receita para a plataforma); em volumes altos a queda chega a ~40%.

## 6. Receita por ticket médio × volume (Pro, taxa de serviço bruta)

`Receita = ingressos pagos × max(ticket × 4,9%; R$ 0,99)` — antes de reembolsos, tributos e custos.

{{t_matriz}}

Com o mínimo, R$ 10 e R$ 20 geram a mesma receita por ingresso. Acima de {{min_breakeven}}, a receita é linear no GMV: **o que importa é o GMV, não o número de ingressos**.

Mesma matriz se o volume for de **um único cliente em um mês no Premium** (2,9% + R$ 497). ✱ = o Premium sairia mais caro para o produtor, então ele ficaria no Pro:

{{t_matriz_prem}}

## 7. Tipos de evento [PROJEÇÃO]

100% dos inscritos pagantes. Premium mostrado só quando é mais barato para o produtor (1 mês de plano mensal, R$ 597). Processamento estimado com a premissa P9 e com a tabela GeffinPay [MODELO]; ele é pago pelo comprador ou pelo produtor, **não pela plataforma**.

{{t_eventos}}

Adaptações e leitura:

- **Meetup de R$ 20** fica abaixo de {{min_breakeven}}, então paga o mínimo de R$ 0,99 (e não R$ 0,98). A maioria dos meetups é gratuita, e aí a receita é zero e o custo é positivo. Incluí um meetup de R$ 10 para mostrar o efeito do Pix fixo: o processamento (12,4% do GMV) pesa mais que a taxa da plataforma.
- **Conferência, congresso e grande evento** são exatamente onde o Premium derruba a receita em 32% a 40%. Um grande evento isolado provavelmente iria para o Enterprise, com taxa ainda menor.
- Em tickets baixos, o maior custo para o comprador é o processamento, não a taxa da plataforma.

## 8. Carteira de clientes [PROJEÇÃO]

### 8.1 Exemplo pedido: 100 pequenos, 30 médios, 10 grandes, 5 corporativos

{{t_carteira_0}}

Os 10 grandes produtores geram 77% da receita. Os 100 pequenos, 3%.

### 8.2 Cenário A — Primeiros clientes

{{t_carteira_1}}

### 8.3 Cenário B — Product-market fit

{{t_carteira_2}}

### 8.4 Cenário C — Escala

{{t_carteira_3}}

### 8.5 Resumo mensal das carteiras

{{t_carteiras_resumo}}

## 9. Números mágicos [PROJEÇÃO]

### 9.1 Com o mix do cenário Base

O mix Base ({{base_clientes}} clientes, {{base_bruta_mes}}/mês) foi escalado proporcionalmente até cada meta. Take rate efetivo do mix: **{{base_take}}** do GMV. Fórmula: `fator = meta ÷ receita mensal do Base`; cada métrica = métrica do Base × fator. Números fracionários de clientes grandes (ex.: 0,2 grande produtor na meta de R$ 10 mil) indicam que essa meta pode ser atingida sem nenhum grande.

{{t_magicos}}

### 9.2 Quantos clientes de um único perfil seriam necessários

`Clientes = meta × 12 ÷ receita anual por cliente do perfil`

{{t_magicos_perfil}}

A coluna "só taxa Pro" é o GMV mínimo em qualquer mix, se ninguém migrar para o Premium e o ticket for de pelo menos {{min_breakeven}}: `GMV = meta ÷ (4,9% × 97%)`. **Toda meta de receita é, antes de tudo, uma meta de GMV: cerca de 21 a 28 vezes a receita desejada.**

## 10. Recorrência [PROJEÇÃO]

Cliente-padrão [PREMISSA]: 300 inscritos por evento, 85% pagos, ticket R$ 80 (R$ 20.400 de GMV por evento).

{{t_rec}}

LTV = margem de contribuição anual × vida média, com `vida média = 1 ÷ (1 − retenção anual)`. Retenção **[PREMISSA]**: não há dado real, por isso a tabela mostra quatro níveis:

{{t_ltv}}

Leitura:

- **Receita anual cresce linearmente com a recorrência até o cliente cruzar o equilíbrio do Premium**; a partir daí, dobrar os eventos (12 → 24) aumenta a receita só 69% e a margem só 13% (os eventos Premium custam mais caro pela premissa P7).
- **Clientes necessários caem na mesma proporção**: para R$ 100 mil/mês, 1.188 clientes de 1 evento/ano ou 99 de 12 eventos/ano.
- **Previsibilidade**: um cliente de 1 evento/ano concentra a receita em ~2 meses (premissa); o de 12 eventos/ano gera receita todos os meses.
- **Recorrência e retenção se multiplicam**: o cliente de 12 eventos/ano com retenção de 85% vale ~56 vezes o de 1 evento/ano com retenção de 30%.

## 11. Concentração de receita [PROJEÇÃO]

{{t_conc}}

Trade-offs (sem julgamento de qual é melhor):

| | 1.000 pequenos | 100 médios | 10 grandes | Mix |
| --- | --- | --- | --- | --- |
| Receita | Menor | Intermediária | Maior | Intermediária |
| Take rate | Cheio (4,95%) | Cheio | Reduzido pelo Premium | Intermediário |
| Esforço comercial e de suporte | Muitos clientes, custo de aquisição pulverizado, suporte self-service | Moderado | Poucos clientes, venda consultiva, plantão | Misto |
| Risco de perder um cliente | Irrelevante | Baixo | Alto: cada um vale 10% | Alto: 4 clientes somam metade da receita |
| Poder de negociação do cliente | Nenhum | Baixo | Alto: pressão por Enterprise | Concentrado nos grandes |
| Volatilidade | Baixa (lei dos grandes números) | Média | Alta: um evento adiado muda o mês | Média-alta |

## 12. Unit economics [PROJEÇÃO]

{{t_unit}}

| Indicador | Fórmula | Situação |
| --- | --- | --- |
| ARPU | receita bruta ÷ clientes ÷ meses | Calculado (tabela) |
| Receita por evento | receita bruta ÷ eventos | Calculado |
| Receita por participante | receita bruta ÷ inscritos | Calculado |
| Take rate efetivo | receita bruta ÷ GMV | Calculado |
| Margem de contribuição | (receita líquida − custos variáveis) ÷ receita bruta | Calculado sobre premissas P4–P8 |
| LTV | margem de contribuição anual × 1 ÷ (1 − retenção anual) | **Falta retenção real**; usada P10 = 60% |
| CAC | gasto de marketing e vendas ÷ novos clientes pagantes | **Falta**: sem dado de gasto nem de conversão. A tabela mostra o **CAC máximo aceitável** |
| Payback | CAC ÷ margem de contribuição mensal por cliente | **Falta CAC**. CAC máximo para payback de 12 meses = margem anual por cliente |

Leitura: o perfil E (comunidade) não sustenta nenhum investimento de aquisição (CAC máximo ~R$ 130). O perfil A também não sustenta venda ativa (~R$ 500). Ambos precisam chegar por canal orgânico ou indicação. B, D e F justificam venda ativa; C justifica venda consultiva.

## 13. Sensibilidade (sobre o cenário Base) [PROJEÇÃO]

Variação da **receita bruta anual**:

{{t_sens_r}}

Variação da **margem de contribuição anual**:

{{t_sens_m}}

Notas:

- **Clientes** é a única alavanca perfeitamente linear.
- **Eventos, participantes e ticket** rendem um pouco menos que proporcionalmente para cima, porque mais clientes cruzam o equilíbrio e migram para o Premium; para baixo, o mínimo de R$ 0,99 amortece um pouco a queda do ticket.
- **Taxa da plataforma** move menos que 1:1 porque mensalidade e antecipação não mudam.
- **Recorrência** (retenção → LTV) é não linear: subir de 60% para 90% multiplica o LTV por 4. Não afeta a receita do ano corrente, afeta o valor acumulado da base.
- **Processamento** não afeta a receita da plataforma (repasse ao custo), mas afeta o preço para o comprador: +50% no Pix leva um ingresso de R$ 80 de {{pix_80}} para {{pix_80_hi}}, o que pode reduzir a conversão (não modelada).

## 14. Riscos

Exposição quantificada nos cenários:

{{t_riscos_q}}

A coluna de capital de giro supõe 50% do GMV no cartão, repassado em D+7 e liquidado pelo GeffinPay em D+30 (23 dias financiados). No parcelado liquidado por parcela, o valor é maior.

| Risco | Premissa → impacto potencial → indicador |
| --- | --- |
| Dependência de grandes eventos | Poucos C/D geram 50% a 84% da receita → um evento adiado ou um cliente perdido derruba o mês → **% da receita dos 10 maiores clientes; receita por cliente mês a mês** |
| Canibalização pelo Premium | Clientes acima de {{prem_be_anual}}/mês migram → ~26% da receita potencial deixa de ser cobrada → **nº de migrações; GMV médio dos assinantes; receita Pro "perdida" por migração** |
| Entra e sai do Premium mensal | Produtores sazonais assinam só no mês de pico → mensalidade quase não entra e a taxa cai → **assinaturas Premium com duração ≤ 3 meses** |
| Baixa recorrência | Cliente de 1 evento/ano gera ~R$ 1 mil/ano → é preciso 12× mais clientes que no caso mensal → **eventos por cliente/ano; % de clientes que criam a 2ª edição ("criar próxima edição")** |
| Ticket muito baixo | Abaixo de {{min_breakeven}}, receita fixa de R$ 0,99 e processamento acima de 10% do GMV → perde para Doity/e-Inscrição no Pix → **distribuição dos tickets; % de pedidos Pix abaixo de R$ 30** |
| Taxa pouco competitiva | 4,9% é a menor pública, mas o total no Pix perde em tickets baixos → conversão menor → **conversão do checkout por faixa de preço e meio de pagamento** |
| Custos de pagamento | Repasse ao custo protege a margem, mas o Pix fixo de R$ 2,49 afeta a competitividade → **custo médio de processamento por pedido e % do GMV; ingressos por pedido** |
| Capital de giro (D+7 × liquidação) | Se o cartão liquidar em D+30, a plataforma financia ~R$ 1,85 mi no Base → risco de caixa → **prazo real de liquidação; saldo financiado** |
| Antecipação | Se a plataforma financia, assume risco de crédito do produtor → **% do GMV antecipado; inadimplência/cancelamento pós-antecipação** |
| Chargebacks | Debitados do produtor; perda quando não há saldo (pós-evento) → **chargeback % do GMV; % não recuperado** |
| Reembolsos até D+7 | Taxa devolvida; sem receita sobre essa venda → **% de ingressos reembolsados em D+7** |
| Sazonalidade | Eventos concentrados (fim de ano, congressos no 2º semestre) → meses com receita abaixo da média → **receita mensal × média móvel de 12 meses** |
| Eventos gratuitos | Custo sem receita (e-mail, IA, suporte) → subsídio cresce com o funil → **custo por conta gratuita; % de contas gratuitas que fazem evento pago em 12 meses** |
| Concentração de receita | Ver seção 11 → **índice de concentração (top 10, top 1)** |
| Custo de aquisição | Pequenos não pagam venda ativa (CAC máximo ~R$ 500) → **CAC por canal e por perfil; payback** |
| Competição | Sympla tem marketplace e escala; concorrentes podem baixar a taxa → **taxa média de concorrentes; motivo de perda de clientes** |
| Pressão sobre taxas | Grandes negociam Enterprise abaixo de 2,9% → take rate do mix cai → **take rate efetivo mensal; % do GMV em Enterprise** |
| Tributos | P4 é uma estimativa; regime e ISS municipal mudam a margem → **carga tributária efetiva** |

## 15. Modelo consolidado [PROJEÇÃO]

### Mensal

{{t_final_m}}

### Anual

{{t_final_a}}

Resultado operacional = margem de contribuição − custos fixos. Como os custos fixos não foram informados, a última coluna da tabela mensal é o **máximo de custo fixo que cada cenário cobre** sem prejuízo. Exemplo: com uma estrutura fixa de R$ 150 mil/mês, o equilíbrio fica próximo do cenário Base.

## 16. Conclusão

### O que precisa acontecer em cada estágio (mix do cenário Base)

{{t_estagios}}

| Meta | O que precisa ser verdade |
| --- | --- |
| R$ 10 mil/mês | ~R$ 280 mil de GMV/mês. Alcançável com ~17 clientes do mix, ou 10 médios, ou 1 grande. Fase de provar que o produto funciona em eventos reais |
| R$ 50 mil/mês | ~R$ 1,4 mi de GMV/mês, ~80 clientes com 3 grandes/corporativos. Exige recorrência comprovada (2ª edição na plataforma) |
| R$ 100 mil/mês | ~R$ 2,8 mi de GMV/mês, ~170 clientes, ~90 eventos/mês. Exige canal de aquisição repetível para médios e ao menos alguns grandes |
| R$ 500 mil/mês | ~R$ 14 mi de GMV/mês, ~840 clientes, ~35 grandes/corporativos. Exige venda consultiva, Enterprise definido e capital de giro resolvido |
| R$ 1 milhão/mês | ~R$ 28 mi de GMV/mês e ~250 mil ingressos pagos/mês (~4% dos ingressos que a Sympla declara vender, 190 mil/dia [REF]), ~1.700 clientes. Exige retenção alta e taxa defendida contra pressão dos grandes |

### Respostas

1. **Principal variável:** o **GMV** (ingressos pagos × ticket). Acima de {{min_breakeven}}, a receita é GMV × take rate, e o take rate é quase fixo (4,9% no Pro, ~3% nos grandes). Número de ingressos só importa isoladamente abaixo de {{min_breakeven}}.
2. **Quantidade de clientes ou volume por cliente:** **volume por cliente.** Um grande produtor equivale a ~300 pequenos. A quantidade de clientes dá estabilidade e reduz concentração, mas não move a receita sozinha: 1.000 pequenos geram menos que 10 grandes.
3. **Recorrência:** muda muito. De 1 para 12 eventos/ano, a receita por cliente sobe 12× e o número de clientes necessários cai 12×. Com retenção de 85% em vez de 30%, o LTV sobe ~4,7×. O freio é o Premium: acima de {{prem_be_anual}}/mês o cliente mais fiel paga proporcionalmente menos.
4. **Combinação:** até R$ 10 mil/mês, qualquer combinação serve, mesmo sem grandes. Entre R$ 50 e R$ 100 mil, os médios (B, F) são a base e 3 a 7 grandes/corporativos fazem a diferença. De R$ 500 mil em diante, a receita depende de dezenas de grandes e corporativos (~55% a 60% da receita) sustentados por centenas de médios. A partir do cenário Base, pequenos e comunidades somam menos de 10% da receita e valem como funil.
5. **Premissas a validar antes de confiar nas projeções:**
   - distribuição real de ticket, tamanho de evento e % de pagantes por perfil;
   - eventos por cliente por ano e % que fazem a 2ª edição na plataforma (retenção);
   - quantos clientes migram para o Premium, e se usam o mensal de forma sazonal;
   - prazo de liquidação do cartão no GeffinPay e quem financia antecipação e repasse D+7;
   - adesão real à antecipação;
   - taxa de reembolso até D+7 e de chargeback;
   - regime tributário e ISS;
   - custo real de e-mail, IA e suporte por evento e por conta;
   - CAC por canal e perfil, e conversão do checkout por faixa de preço e meio de pagamento;
   - custos fixos da operação.
6. **Métricas desde o MVP:**
   - **GMV mensal** e **take rate efetivo** (receita ÷ GMV);
   - **ingressos pagos**, **ticket médio** e **% de inscrições pagas**;
   - **eventos por cliente** e **% de clientes com 2ª edição** (retenção por coorte);
   - **receita por cliente** e **concentração** (top 1, top 10);
   - **conversão do checkout** por meio de pagamento e faixa de preço; **ingressos por pedido**;
   - **migrações para o Premium** e receita Pro deixada de cobrar;
   - **reembolso D+7**, **chargeback**, **% do GMV antecipado**;
   - **custo variável por evento e por inscrito** (e-mail, IA, suporte), separado entre gratuitos e pagos;
   - **CAC e payback por perfil**, assim que houver gasto de aquisição;
   - **conversão de contas gratuitas em pagantes**.
