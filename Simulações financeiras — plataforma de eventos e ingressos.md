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

1. **O Premium não é "a segunda maior receita": é um desconto por volume.** Pela própria regra do modelo, o produtor só ganha em migrar quando vende mais de R$ 24.850/mês, e acima desse ponto a plataforma passa a receber **menos** dele. Nas simulações, os clientes que migram deixam de pagar cerca de um quarto da receita que pagariam no Pro (seção 14). O Premium só aumenta receita quando alguém abaixo do equilíbrio assina por causa do white label, dos assentos ou dos leads.
2. **O Premium permite "entrar e sair".** O equilíbrio do plano mensal é R$ 29.850 num mês. Um congresso com R$ 300 mil em vendas concentradas em 2 meses pode assinar o mensal por 2 meses (R$ 1.194) e pagar 2,9% em vez de 4,9%, economizando cerca de R$ 4.800. Nada no modelo impede isso. Nas simulações, supomos o plano anual (premissa P13), que é o caso mais favorável à plataforma.
3. **O equilíbrio anual do Premium é R$ 298.200 de GMV por ano**, não por mês. Produtores sazonais que vendem esse volume em poucos meses também têm incentivo a migrar.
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

O mínimo de R$ 0,99 só atua abaixo de **R$ 20,20** (R$ 0,99 ÷ 4,9%).

### 2.2 Taxa efetiva por ingresso

| Ticket | Pro: receita/ingresso | Pro: take rate | Premium: receita/ingresso (sem mensalidade) | Premium: take rate |
| --- | ---: | ---: | ---: | ---: |
| R$ 5,00 | R$ 0,99 | 19,80% | R$ 0,15 | 2,9% |
| R$ 10,00 | R$ 0,99 | 9,90% | R$ 0,29 | 2,9% |
| R$ 15,00 | R$ 0,99 | 6,60% | R$ 0,43 | 2,9% |
| R$ 20,00 | R$ 0,99 | 4,95% | R$ 0,58 | 2,9% |
| R$ 20,20 | R$ 0,99 | 4,90% | R$ 0,59 | 2,9% |
| R$ 30,00 | R$ 1,47 | 4,90% | R$ 0,87 | 2,9% |
| R$ 50,00 | R$ 2,45 | 4,90% | R$ 1,45 | 2,9% |
| R$ 100,00 | R$ 4,90 | 4,90% | R$ 2,90 | 2,9% |
| R$ 300,00 | R$ 14,70 | 4,90% | R$ 8,70 | 2,9% |
| R$ 1.000,00 | R$ 49,00 | 4,90% | R$ 29,00 | 2,9% |

### 2.3 Respostas

| Pergunta | Resposta |
| --- | --- |
| Taxa efetiva por ingresso | Pro: 4,9% a partir de R$ 20,20; abaixo disso, o mínimo eleva a taxa (9,9% em R$ 10, 19,8% em R$ 5). Premium: 2,9% + mensalidade diluída |
| Valor mínimo | Sim: R$ 0,99 por ingresso no Pro. Não há no Premium |
| Valor máximo | **Não há teto.** Um ingresso de R$ 1.000 paga R$ 49 no Pro. O teto na prática é o Premium (que o produtor escolhe) |
| Gratuitos × pagos | Gratuito não paga nada, em nenhum plano |
| Pequenos × grandes | Mesma taxa por ingresso; grandes migram para o Premium acima de R$ 24.850/mês e passam a pagar menos |
| Ocasionais × recorrentes | O preço não diferencia. A diferença aparece só pelo volume (Premium). Não há desconto por fidelidade |
| Planos | Sim: Grátis, Pro, Premium e Enterprise |
| Serviços adicionais | Antecipação. Recursos avançados estão dentro do Premium, não vendidos avulsos |
| Impacto no organizador (se absorver) | Perde 4,9% + processamento (2,5% a 12% do GMV conforme o ticket e o meio de pagamento, seção 7) |
| Impacto no participante (se repassada) | Paga 4,9% + processamento. Ex.: ingresso de R$ 80 no Pix sai por R$ 86,41 |
| Quem absorve | O produtor escolhe. Em AC, RR, ES, RJ e Fortaleza a lei pode obrigá-lo a absorver |
| Ticket necessário para gerar receita | Receita = ingressos × max(4,9% × ticket; R$ 0,99). Ex.: R$ 10 mil/mês exigem 10.101 ingressos até R$ 20,20, 4.082 a R$ 50, 2.041 a R$ 100 ou 408 a R$ 500 (antes de reembolsos) |

## 3. Perfis de clientes [PREMISSA P11]

Referências públicas para calibrar [REF]: a Doity declara R$ 350 mi em vendas, 25 mi de inscrições e 300 mil eventos — cerca de **83 inscrições por evento e R$ 14 por inscrição** (incluindo gratuitas). A e-Inscrição declara 7,8 mi de inscrições em 117 mil eventos — cerca de **67 por evento**. Ou seja, o evento típico do mercado é pequeno; os perfis abaixo têm médias maiores e precisam ser validados.

- **A — Pequeno organizador:** independentes, eventos locais, 3/ano.
- **B — Organizador médio:** empresas, comunidades estruturadas, instituições, 6/ano.
- **C — Grande produtor:** milhares de pessoas, 10 eventos/ano, ticket médio/alto.
- **D — Corporativo/congresso:** conferências e treinamentos, ticket alto; 15% de cortesias (palestrantes, patrocinadores, staff).
- **E — Comunidade/meetup:** mensal, 70% gratuito. Receita quase nula; importa como funil.
- **F — Festas e casas com promoters:** mensal, 100% pago, ticket R$ 60. Segmento citado no modelo (promoters via split).

| Perfil | Eventos/ano | Inscritos/evento | % pagos | Ticket | GMV/ano | Plano | Receita bruta/ano | Take rate | Margem contrib./ano | Receita/evento |
| --- | ---: | ---: | ---: | ---: | ---: | :---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 3 | 150 | 80% | R$ 40 | R$ 14.400 | Pro | R$ 713 | 4,95% | R$ 589 | R$ 238 |
| B — Organizador médio | 6 | 600 | 85% | R$ 80 | R$ 244.800 | Pro | R$ 12.122 | 4,95% | R$ 10.663 | R$ 2.020 |
| C — Grande produtor | 10 | 5.000 | 95% | R$ 150 | R$ 7,12 mi | Premium | R$ 217.006 | 3,05% | R$ 188.248 | R$ 21.701 |
| D — Corporativo / congresso | 4 | 800 | 85% | R$ 450 | R$ 1,22 mi | Premium | R$ 42.219 | 3,45% | R$ 36.550 | R$ 10.555 |
| E — Comunidade / meetup | 12 | 80 | 30% | R$ 25 | R$ 7.200 | Pro | R$ 357 | 4,95% | R$ 153 | R$ 30 |
| F — Festas e casas com promoters | 12 | 1.000 | 100% | R$ 60 | R$ 720.000 | Premium | R$ 27.290 | 3,79% | R$ 20.826 | R$ 2.274 |

Plano que cada perfil escolheria e quanto isso custa à plataforma:

| Perfil | Receita se Pro | Receita se Premium | Diferença (Pro − Premium) | Plano racional p/ o cliente |
| --- | ---: | ---: | ---: | ---: |
| A | R$ 713 | R$ 6.391 | −R$ 5.677 | Pro |
| B | R$ 12.122 | R$ 13.215 | −R$ 1.092 | Pro |
| C | R$ 352.830 | R$ 217.006 | R$ 135.824 | Premium |
| D | R$ 60.612 | R$ 42.219 | R$ 18.394 | Premium |
| E | R$ 357 | R$ 6.177 | −R$ 5.821 | Pro |
| F | R$ 35.654 | R$ 27.290 | R$ 8.364 | Premium |

Leitura: um único grande produtor (C) no Pro geraria mais receita que ~490 pequenos organizadores; mesmo no Premium, equivale a ~300. Ao migrar para o Premium, ele reduz a receita em ~38%.

## 4. Cenários de volume [PROJEÇÃO]

Clientes por perfil em cada cenário:

| Cenário | A | B | C | D | E | F | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 20 | 3 | 0 | 1 | 10 | 1 | 35 |
| 2. Inicial | 50 | 10 | 1 | 2 | 30 | 3 | 96 |
| 3. Base | 150 | 40 | 4 | 8 | 80 | 10 | 292 |
| 4. Crescimento | 500 | 120 | 12 | 25 | 250 | 30 | 937 |
| 5. Escala | 2.000 | 400 | 40 | 80 | 1.000 | 100 | 3.620 |

### Anual

| Cenário | Clientes | Eventos | Inscritos/evento | Inscritos | Ingressos pagos | Ticket médio | GMV | Receita bruta | Tributos | Receita líquida | Custos variáveis | Margem contrib. | MC % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 214 | 208 | 44.600 | 33.980 | R$ 89 | R$ 3,04 mi | R$ 123.704 | R$ 10.700 | R$ 113.004 | R$ 10.337 | R$ 102.667 | 83% |
| 2. Inicial | 96 | 624 | 288 | 179.700 | 146.180 | R$ 103 | R$ 15,12 mi | R$ 550.891 | R$ 47.652 | R$ 503.239 | R$ 38.767 | R$ 464.472 | 84% |
| 3. Base | 292 | 1.842 | 344 | 633.900 | 531.200 | R$ 109 | R$ 58,02 mi | R$ 2,10 mi | R$ 181.569 | R$ 1,92 mi | R$ 136.809 | R$ 1,78 mi | 85% |
| 4. Crescimento | 937 | 5.800 | 334 | 1.937.000 | 1.617.200 | R$ 109 | R$ 176,08 mi | R$ 6,38 mi | R$ 551.752 | R$ 5,83 mi | R$ 417.303 | R$ 5,41 mi | 85% |
| 5. Escala | 3.620 | 22.320 | 303 | 6.756.000 | 5.549.600 | R$ 106 | R$ 588,84 mi | R$ 21,42 mi | R$ 1,85 mi | R$ 19,57 mi | R$ 1,43 mi | R$ 18,13 mi | 85% |

### Mensal (anual ÷ 12)

| Cenário | Clientes | Eventos | Inscritos/evento | Inscritos | Ingressos pagos | Ticket médio | GMV | Receita bruta | Tributos | Receita líquida | Custos variáveis | Margem contrib. | MC % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 18 | 208 | 3.717 | 2.832 | R$ 89 | R$ 253.200 | R$ 10.309 | R$ 892 | R$ 9.417 | R$ 861 | R$ 8.556 | 83% |
| 2. Inicial | 96 | 52 | 288 | 14.975 | 12.182 | R$ 103 | R$ 1,26 mi | R$ 45.908 | R$ 3.971 | R$ 41.937 | R$ 3.231 | R$ 38.706 | 84% |
| 3. Base | 292 | 154 | 344 | 52.825 | 44.267 | R$ 109 | R$ 4,83 mi | R$ 174.922 | R$ 15.131 | R$ 159.792 | R$ 11.401 | R$ 148.391 | 85% |
| 4. Crescimento | 937 | 483 | 334 | 161.417 | 134.767 | R$ 109 | R$ 14,67 mi | R$ 531.553 | R$ 45.979 | R$ 485.574 | R$ 34.775 | R$ 450.799 | 85% |
| 5. Escala | 3.620 | 1.860 | 303 | 563.000 | 462.467 | R$ 106 | R$ 49,07 mi | R$ 1,78 mi | R$ 154.392 | R$ 1,63 mi | R$ 119.499 | R$ 1,51 mi | 85% |

Fórmulas: GMV = ingressos pagos × ticket; receita bruta pela seção 2.1; tributos = 8,65% × bruta; custos variáveis = inscritos × R$ 0,05 + eventos × (R$ 10 ou R$ 250) + 0,05% × GMV + funding da antecipação. **A margem de contribuição de ~85% não é lucro**: dela saem os custos fixos, que não foram informados.

## 5. Receita por quantidade de ingressos pagos

Ticket médio de R$ 80 **[PREMISSA]**, próximo do médio dos perfis A, B e F. A coluna Premium supõe **um único cliente vendendo esse volume em um mês**, para mostrar a partir de onde ele migra.

| Ingressos pagos | Ticket médio | Volume (GMV) | Receita Pro (4,9%) | Receita Premium (2,9% + R$ 497, 1 cliente/mês) | Pro após reembolsos e tributos |
| --- | ---: | ---: | ---: | ---: | ---: |
| 100 | R$ 80 | R$ 8.000 | R$ 392 | R$ 729 | R$ 347 |
| 500 | R$ 80 | R$ 40.000 | R$ 1.960 | R$ 1.657 | R$ 1.737 |
| 1.000 | R$ 80 | R$ 80.000 | R$ 3.920 | R$ 2.817 | R$ 3.473 |
| 5.000 | R$ 80 | R$ 400.000 | R$ 19.600 | R$ 12.097 | R$ 17.367 |
| 10.000 | R$ 80 | R$ 800.000 | R$ 39.200 | R$ 23.697 | R$ 34.735 |
| 50.000 | R$ 80 | R$ 4,00 mi | R$ 196.000 | R$ 116.497 | R$ 173.675 |
| 100.000 | R$ 80 | R$ 8,00 mi | R$ 392.000 | R$ 232.497 | R$ 347.349 |
| 500.000 | R$ 80 | R$ 40,00 mi | R$ 1,96 mi | R$ 1,16 mi | R$ 1,74 mi |
| 1.000.000 | R$ 80 | R$ 80,00 mi | R$ 3,92 mi | R$ 2,32 mi | R$ 3,47 mi |

A partir de ~500 ingressos/mês a R$ 80 (R$ 40 mil de GMV) o Premium já sai mais barato para o produtor (−15% de receita para a plataforma); em volumes altos a queda chega a ~40%.

## 6. Receita por ticket médio × volume (Pro, taxa de serviço bruta)

`Receita = ingressos pagos × max(ticket × 4,9%; R$ 0,99)` — antes de reembolsos, tributos e custos.

| Ingressos pagos | Ticket R$ 10 | Ticket R$ 20 | Ticket R$ 50 | Ticket R$ 100 | Ticket R$ 200 | Ticket R$ 500 | Ticket R$ 1.000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | R$ 99 | R$ 99 | R$ 245 | R$ 490 | R$ 980 | R$ 2.450 | R$ 4.900 |
| 500 | R$ 495 | R$ 495 | R$ 1.225 | R$ 2.450 | R$ 4.900 | R$ 12.250 | R$ 24.500 |
| 1.000 | R$ 990 | R$ 990 | R$ 2.450 | R$ 4.900 | R$ 9.800 | R$ 24.500 | R$ 49.000 |
| 5.000 | R$ 4.950 | R$ 4.950 | R$ 12.250 | R$ 24.500 | R$ 49.000 | R$ 122.500 | R$ 245.000 |
| 10.000 | R$ 9.900 | R$ 9.900 | R$ 24.500 | R$ 49.000 | R$ 98.000 | R$ 245.000 | R$ 490.000 |
| 50.000 | R$ 49.500 | R$ 49.500 | R$ 122.500 | R$ 245.000 | R$ 490.000 | R$ 1,23 mi | R$ 2,45 mi |
| 100.000 | R$ 99.000 | R$ 99.000 | R$ 245.000 | R$ 490.000 | R$ 980.000 | R$ 2,45 mi | R$ 4,90 mi |
| **Receita por ingresso** | **R$ 0,99** | **R$ 0,99** | **R$ 2,45** | **R$ 4,90** | **R$ 9,80** | **R$ 24,50** | **R$ 49,00** |
| **Take rate efetivo** | **9,90%** | **4,95%** | **4,90%** | **4,90%** | **4,90%** | **4,90%** | **4,90%** |

Com o mínimo, R$ 10 e R$ 20 geram a mesma receita por ingresso. Acima de R$ 20,20, a receita é linear no GMV: **o que importa é o GMV, não o número de ingressos**.

Mesma matriz se o volume for de **um único cliente em um mês no Premium** (2,9% + R$ 497). ✱ = o Premium sairia mais caro para o produtor, então ele ficaria no Pro:

| Ingressos pagos/mês | Ticket R$ 10 | Ticket R$ 20 | Ticket R$ 50 | Ticket R$ 100 | Ticket R$ 200 | Ticket R$ 500 | Ticket R$ 1.000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 | R$ 526 ✱ | R$ 555 ✱ | R$ 642 ✱ | R$ 787 ✱ | R$ 1.077 ✱ | R$ 1.947 | R$ 3.397 |
| 500 | R$ 642 ✱ | R$ 787 ✱ | R$ 1.222 | R$ 1.947 | R$ 3.397 | R$ 7.747 | R$ 14.997 |
| 1.000 | R$ 787 | R$ 1.077 ✱ | R$ 1.947 | R$ 3.397 | R$ 6.297 | R$ 14.997 | R$ 29.497 |
| 5.000 | R$ 1.947 | R$ 3.397 | R$ 7.747 | R$ 14.997 | R$ 29.497 | R$ 72.997 | R$ 145.497 |
| 10.000 | R$ 3.397 | R$ 6.297 | R$ 14.997 | R$ 29.497 | R$ 58.497 | R$ 145.497 | R$ 290.497 |
| 50.000 | R$ 14.997 | R$ 29.497 | R$ 72.997 | R$ 145.497 | R$ 290.497 | R$ 725.497 | R$ 1,45 mi |
| 100.000 | R$ 29.497 | R$ 58.497 | R$ 145.497 | R$ 290.497 | R$ 580.497 | R$ 1,45 mi | R$ 2,90 mi |

## 7. Tipos de evento [PROJEÇÃO]

100% dos inscritos pagantes. Premium mostrado só quando é mais barato para o produtor (1 mês de plano mensal, R$ 597). Processamento estimado com a premissa P9 e com a tabela GeffinPay [MODELO]; ele é pago pelo comprador ou pelo produtor, **não pela plataforma**.

| Evento | Plano | GMV | Receita bruta | Take rate | Processamento GeffinPay (repasse, não é receita) | Tributos | Receita líquida | Custos variáveis | Margem contrib. | MC % |
| --- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Meetup pago (100 × R$ 20) | Pro | R$ 2.000 | R$ 100 | 5,00% | R$ 145 (7,3%) | R$ 9 | R$ 91 | R$ 16 | R$ 75 | 75% |
| Workshop (200 × R$ 100) | Pro | R$ 20.000 | R$ 990 | 4,95% | R$ 653 (3,3%) | R$ 86 | R$ 905 | R$ 34 | R$ 871 | 88% |
| Conferência (1.000 × R$ 150) | Pro | R$ 150.000 | R$ 7.428 | 4,95% | R$ 4.399 (2,9%) | R$ 643 | R$ 6.785 | R$ 165 | R$ 6.620 | 89% |
| Conferência (1.000 × R$ 150) | Premium | R$ 150.000 | R$ 5.040 | 3,36% | R$ 4.399 (2,9%) | R$ 436 | R$ 4.604 | R$ 405 | R$ 4.199 | 83% |
| Congresso (5.000 × R$ 300) | Pro | R$ 1,50 mi | R$ 74.280 | 4,95% | R$ 38.985 (2,6%) | R$ 6.425 | R$ 67.855 | R$ 1.310 | R$ 66.545 | 90% |
| Congresso (5.000 × R$ 300) | Premium | R$ 1,50 mi | R$ 45.027 | 3,00% | R$ 38.985 (2,6%) | R$ 3.895 | R$ 41.132 | R$ 1.550 | R$ 39.582 | 88% |
| Grande evento (20.000 × R$ 500) | Pro | R$ 10,00 mi | R$ 495.200 | 4,95% | R$ 246.560 (2,5%) | R$ 42.835 | R$ 452.365 | R$ 8.010 | R$ 444.355 | 90% |
| Grande evento (20.000 × R$ 500) | Premium | R$ 10,00 mi | R$ 296.797 | 2,97% | R$ 246.560 (2,5%) | R$ 25.673 | R$ 271.124 | R$ 8.250 | R$ 262.874 | 89% |
| Meetup a R$ 10 (100 × R$ 10) | Pro | R$ 1.000 | R$ 98 | 9,80% | R$ 124 (12,4%) | R$ 8 | R$ 90 | R$ 16 | R$ 74 | 75% |

Adaptações e leitura:

- **Meetup de R$ 20** fica abaixo de R$ 20,20, então paga o mínimo de R$ 0,99 (e não R$ 0,98). A maioria dos meetups é gratuita, e aí a receita é zero e o custo é positivo. Incluí um meetup de R$ 10 para mostrar o efeito do Pix fixo: o processamento (12,4% do GMV) pesa mais que a taxa da plataforma.
- **Conferência, congresso e grande evento** são exatamente onde o Premium derruba a receita em 32% a 40%. Um grande evento isolado provavelmente iria para o Enterprise, com taxa ainda menor.
- Em tickets baixos, o maior custo para o comprador é o processamento, não a taxa da plataforma.

## 8. Carteira de clientes [PROJEÇÃO]

### 8.1 Exemplo pedido: 100 pequenos, 30 médios, 10 grandes, 5 corporativos

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita/mês | Receita/ano | % da receita |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 100 | 25,0 | 300 | 45.000 | R$ 40 | R$ 120.000 | R$ 1,44 mi | R$ 5.942 | R$ 71.309 | 3% |
| B — Organizador médio | 30 | 15,0 | 180 | 108.000 | R$ 80 | R$ 612.000 | R$ 7,34 mi | R$ 30.306 | R$ 363.675 | 13% |
| C — Grande produtor | 10 | 8,3 | 100 | 500.000 | R$ 150 | R$ 5,94 mi | R$ 71,25 mi | R$ 180.839 | R$ 2,17 mi | 77% |
| D — Corporativo / congresso | 5 | 1,7 | 20 | 16.000 | R$ 450 | R$ 510.000 | R$ 6,12 mi | R$ 17.591 | R$ 211.094 | 7% |
| **Total** | **145** | **50,0** | **600** | **669.000** | **R$ 140** | **R$ 7,18 mi** | **R$ 86,15 mi** | **R$ 234.679** | **R$ 2,82 mi** | **100%** |

Os 10 grandes produtores geram 77% da receita. Os 100 pequenos, 3%.

### 8.2 Cenário A — Primeiros clientes

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita/mês | Receita/ano | % da receita |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 30 | 7,5 | 90 | 13.500 | R$ 40 | R$ 36.000 | R$ 432.000 | R$ 1.783 | R$ 21.393 | 14% |
| B — Organizador médio | 5 | 2,5 | 30 | 18.000 | R$ 80 | R$ 102.000 | R$ 1,22 mi | R$ 5.051 | R$ 60.612 | 39% |
| D — Corporativo / congresso | 1 | 0,3 | 4 | 3.200 | R$ 450 | R$ 102.000 | R$ 1,22 mi | R$ 3.518 | R$ 42.219 | 27% |
| E — Comunidade / meetup | 15 | 15,0 | 180 | 14.400 | R$ 25 | R$ 9.000 | R$ 108.000 | R$ 446 | R$ 5.348 | 3% |
| F — Festas e casas com promoters | 1 | 1,0 | 12 | 12.000 | R$ 60 | R$ 60.000 | R$ 720.000 | R$ 2.274 | R$ 27.290 | 17% |
| **Total** | **52** | **26,3** | **316** | **61.100** | **R$ 82** | **R$ 309.000** | **R$ 3,71 mi** | **R$ 13.072** | **R$ 156.863** | **100%** |

### 8.3 Cenário B — Product-market fit

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita/mês | Receita/ano | % da receita |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 300 | 75,0 | 900 | 135.000 | R$ 40 | R$ 360.000 | R$ 4,32 mi | R$ 17.827 | R$ 213.926 | 7% |
| B — Organizador médio | 60 | 30,0 | 360 | 216.000 | R$ 80 | R$ 1,22 mi | R$ 14,69 mi | R$ 60.612 | R$ 727.350 | 24% |
| C — Grande produtor | 5 | 4,2 | 50 | 250.000 | R$ 150 | R$ 2,97 mi | R$ 35,62 mi | R$ 90.419 | R$ 1,09 mi | 36% |
| D — Corporativo / congresso | 10 | 3,3 | 40 | 32.000 | R$ 450 | R$ 1,02 mi | R$ 12,24 mi | R$ 35.182 | R$ 422.189 | 14% |
| E — Comunidade / meetup | 150 | 150,0 | 1.800 | 144.000 | R$ 25 | R$ 90.000 | R$ 1,08 mi | R$ 4.457 | R$ 53.482 | 2% |
| F — Festas e casas com promoters | 20 | 20,0 | 240 | 240.000 | R$ 60 | R$ 1,20 mi | R$ 14,40 mi | R$ 45.484 | R$ 545.808 | 18% |
| **Total** | **545** | **282,5** | **3.390** | **1.017.000** | **R$ 98** | **R$ 6,86 mi** | **R$ 82,35 mi** | **R$ 253.982** | **R$ 3,05 mi** | **100%** |

### 8.4 Cenário C — Escala

| Perfil | Clientes | Eventos/mês | Eventos/ano | Inscritos/ano | Ticket médio | GMV/mês | GMV/ano | Receita/mês | Receita/ano | % da receita |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A — Pequeno organizador | 3.000 | 750,0 | 9.000 | 1.350.000 | R$ 40 | R$ 3,60 mi | R$ 43,20 mi | R$ 178.272 | R$ 2,14 mi | 7% |
| B — Organizador médio | 600 | 300,0 | 3.600 | 2.160.000 | R$ 80 | R$ 12,24 mi | R$ 146,88 mi | R$ 606.125 | R$ 7,27 mi | 23% |
| C — Grande produtor | 60 | 50,0 | 600 | 3.000.000 | R$ 150 | R$ 35,62 mi | R$ 427,50 mi | R$ 1,09 mi | R$ 13,02 mi | 41% |
| D — Corporativo / congresso | 120 | 40,0 | 480 | 384.000 | R$ 450 | R$ 12,24 mi | R$ 146,88 mi | R$ 422.189 | R$ 5,07 mi | 16% |
| E — Comunidade / meetup | 1.500 | 1.500,0 | 18.000 | 1.440.000 | R$ 25 | R$ 900.000 | R$ 10,80 mi | R$ 44.568 | R$ 534.816 | 2% |
| F — Festas e casas com promoters | 150 | 150,0 | 1.800 | 1.800.000 | R$ 60 | R$ 9,00 mi | R$ 108,00 mi | R$ 341.130 | R$ 4,09 mi | 13% |
| **Total** | **5.430** | **2.790,0** | **33.480** | **10.134.000** | **R$ 106** | **R$ 73,61 mi** | **R$ 883,26 mi** | **R$ 2,68 mi** | **R$ 32,13 mi** | **100%** |

### 8.5 Resumo mensal das carteiras

| Cenário | Clientes | Eventos | Inscritos/evento | Inscritos | Ingressos pagos | Ticket médio | GMV | Receita bruta | Tributos | Receita líquida | Custos variáveis | Margem contrib. | MC % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Exemplo (100/30/10/5) | 145 | 50 | 1.115 | 55.750 | 51.367 | R$ 140 | R$ 7,18 mi | R$ 234.679 | R$ 20.300 | R$ 214.379 | R$ 10.713 | R$ 203.666 | 87% |
| A. Primeiros clientes | 52 | 26 | 193 | 5.092 | 3.762 | R$ 82 | R$ 309.000 | R$ 13.072 | R$ 1.131 | R$ 11.941 | R$ 1.054 | R$ 10.887 | 83% |
| B. Product-market fit | 545 | 282 | 300 | 84.750 | 69.958 | R$ 98 | R$ 6,86 mi | R$ 253.982 | R$ 21.969 | R$ 232.013 | R$ 18.466 | R$ 213.546 | 84% |
| C. Escala | 5.430 | 2.790 | 303 | 844.500 | 693.700 | R$ 106 | R$ 73,61 mi | R$ 2,68 mi | R$ 231.588 | R$ 2,45 mi | R$ 179.248 | R$ 2,27 mi | 85% |

## 9. Números mágicos [PROJEÇÃO]

### 9.1 Com o mix do cenário Base

O mix Base (292 clientes, R$ 174.922/mês) foi escalado proporcionalmente até cada meta. Take rate efetivo do mix: **3,62%** do GMV. Fórmula: `fator = meta ÷ receita mensal do Base`; cada métrica = métrica do Base × fator. Números fracionários de clientes grandes (ex.: 0,2 grande produtor na meta de R$ 10 mil) indicam que essa meta pode ser atingida sem nenhum grande.

| Meta de receita bruta | Clientes | Eventos/mês | Inscritos/mês | Ingressos pagos/mês | Ticket médio | GMV/mês | Margem contrib./mês |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R$ 10 mil/mês | 17 | 9 | 3.020 | 2.531 | R$ 109 | R$ 276.408 | R$ 8.483 |
| R$ 50 mil/mês | 83 | 44 | 15.100 | 12.653 | R$ 109 | R$ 1,38 mi | R$ 42.416 |
| R$ 100 mil/mês | 167 | 88 | 30.199 | 25.306 | R$ 109 | R$ 2,76 mi | R$ 84.832 |
| R$ 500 mil/mês | 835 | 439 | 150.996 | 126.532 | R$ 109 | R$ 13,82 mi | R$ 424.162 |
| R$ 1 milhão/mês | 1.669 | 878 | 301.991 | 253.065 | R$ 109 | R$ 27,64 mi | R$ 848.324 |
| R$ 10 milhões/ano | 1.391 | 731 | 251.659 | 210.887 | R$ 109 | R$ 23,03 mi | R$ 706.937 |

### 9.2 Quantos clientes de um único perfil seriam necessários

`Clientes = meta × 12 ÷ receita anual por cliente do perfil`

| Meta | Só A | Só B | Só C | Só D | Só E | Só F | GMV/mês se só taxa Pro (ticket ≥ R$ 20,20, sem antecipação) | GMV/mês no mix Base |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| R$ 10 mil/mês | 168 | 10 | 1 | 3 | 337 | 4 | R$ 210.393 | R$ 276.408 |
| R$ 50 mil/mês | 841 | 49 | 3 | 14 | 1.683 | 22 | R$ 1,05 mi | R$ 1,38 mi |
| R$ 100 mil/mês | 1.683 | 99 | 6 | 28 | 3.366 | 44 | R$ 2,10 mi | R$ 2,76 mi |
| R$ 500 mil/mês | 8.414 | 495 | 28 | 142 | 16.828 | 220 | R$ 10,52 mi | R$ 13,82 mi |
| R$ 1 milhão/mês | 16.828 | 990 | 55 | 284 | 33.656 | 440 | R$ 21,04 mi | R$ 27,64 mi |
| R$ 10 milhões/ano | 14.024 | 825 | 46 | 237 | 28.047 | 366 | R$ 17,53 mi | R$ 23,03 mi |

A coluna "só taxa Pro" é o GMV mínimo em qualquer mix, se ninguém migrar para o Premium e o ticket for de pelo menos R$ 20,20: `GMV = meta ÷ (4,9% × 97%)`. **Toda meta de receita é, antes de tudo, uma meta de GMV: cerca de 21 a 28 vezes a receita desejada.**

## 10. Recorrência [PROJEÇÃO]

Cliente-padrão [PREMISSA]: 300 inscritos por evento, 85% pagos, ticket R$ 80 (R$ 20.400 de GMV por evento).

| Eventos/ano | GMV/ano | Plano racional | Receita/ano se ficar no Pro | Receita/ano (plano racional) | ARPU/mês | Margem contrib./ano | Clientes p/ R$ 100 mil/mês | Meses com venda (PREMISSA) | Peso do maior mês |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | R$ 20.400 | Pro | R$ 1.010 | R$ 1.010 | R$ 84 | R$ 884 | 1.188 | 2 de 12 | 50% |
| 4 | R$ 81.600 | Pro | R$ 4.041 | R$ 4.041 | R$ 337 | R$ 3.534 | 297 | 8 de 12 | 12% |
| 12 | R$ 244.800 | Pro | R$ 12.122 | R$ 12.122 | R$ 1.010 | R$ 10.603 | 99 | 12 de 12 | 8% |
| 24 | R$ 489.600 | Premium | R$ 24.245 | R$ 20.466 | R$ 1.705 | R$ 11.993 | 59 | 12 de 12 | 8% |

LTV = margem de contribuição anual × vida média, com `vida média = 1 ÷ (1 − retenção anual)`. Retenção **[PREMISSA]**: não há dado real, por isso a tabela mostra quatro níveis:

| Eventos/ano | Retenção anual 30% (vida 1,4 anos) | Retenção anual 50% (vida 2,0 anos) | Retenção anual 70% (vida 3,3 anos) | Retenção anual 85% (vida 6,7 anos) |
| --- | ---: | ---: | ---: | ---: |
| 1 | R$ 1.262 | R$ 1.767 | R$ 2.945 | R$ 5.890 |
| 4 | R$ 5.049 | R$ 7.068 | R$ 11.781 | R$ 23.561 |
| 12 | R$ 15.146 | R$ 21.205 | R$ 35.342 | R$ 70.684 |
| 24 | R$ 17.133 | R$ 23.986 | R$ 39.976 | R$ 79.953 |

Leitura:

- **Receita anual cresce linearmente com a recorrência até o cliente cruzar o equilíbrio do Premium**; a partir daí, dobrar os eventos (12 → 24) aumenta a receita só 69% e a margem só 13% (os eventos Premium custam mais caro pela premissa P7).
- **Clientes necessários caem na mesma proporção**: para R$ 100 mil/mês, 1.188 clientes de 1 evento/ano ou 99 de 12 eventos/ano.
- **Previsibilidade**: um cliente de 1 evento/ano concentra a receita em ~2 meses (premissa); o de 12 eventos/ano gera receita todos os meses.
- **Recorrência e retenção se multiplicam**: o cliente de 12 eventos/ano com retenção de 85% vale ~56 vezes o de 1 evento/ano com retenção de 30%.

## 11. Concentração de receita [PROJEÇÃO]

| Carteira | Receita/ano | Receita/mês | Eventos/ano | Inscritos/ano | GMV/ano | Take rate | Peso do maior cliente | Clientes = 50% da receita | % recorrente (mensalidade) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1.000 pequenos (A) | R$ 713.088 | R$ 59.424 | 3.000 | 450.000 | R$ 14,40 mi | 4,95% | 0,1% | 501 | 0% |
| 100 médios (B) | R$ 1,21 mi | R$ 101.021 | 600 | 360.000 | R$ 24,48 mi | 4,95% | 1,0% | 51 | 0% |
| 10 grandes (C) | R$ 2,17 mi | R$ 180.839 | 100 | 500.000 | R$ 71,25 mi | 3,05% | 10,0% | 5 | 3% |
| Mix: 400 A + 40 B + 4 C | R$ 1,64 mi | R$ 136.513 | 1.480 | 524.000 | R$ 44,05 mi | 3,72% | 13,2% | 4 | 1% |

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

| Perfil | ARPU/mês | Receita/evento | Receita/inscrito | Take rate efetivo | MC % | LTV (margem, ret. 60%) | CAC máx. (LTV/CAC = 3) | CAC máx. (payback 12 meses) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | R$ 59 | R$ 238 | R$ 1,58 | 4,95% | 83% | R$ 1.472 | R$ 491 | R$ 589 |
| B | R$ 1.010 | R$ 2.020 | R$ 3,37 | 4,95% | 88% | R$ 26.656 | R$ 8.885 | R$ 10.663 |
| C | R$ 18.084 | R$ 21.701 | R$ 4,34 | 3,05% | 87% | R$ 470.620 | R$ 156.873 | R$ 188.248 |
| D | R$ 3.518 | R$ 10.555 | R$ 13,19 | 3,45% | 87% | R$ 91.375 | R$ 30.458 | R$ 36.550 |
| E | R$ 30 | R$ 30 | R$ 0,37 | 4,95% | 43% | R$ 382 | R$ 127 | R$ 153 |
| F | R$ 2.274 | R$ 2.274 | R$ 2,27 | 3,79% | 76% | R$ 52.064 | R$ 17.355 | R$ 20.826 |
| **Base (mix)** | R$ 599 | R$ 1.140 | R$ 3,31 | 3,62% | 85% | R$ 15.246 | R$ 5.082 | R$ 6.098 |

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

| Variável | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Número de clientes | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| Eventos por cliente | -46,9% | -23,4% | -9,4% | +9,4% | +23,2% | +44,3% |
| Participantes por evento | -46,9% | -23,4% | -9,4% | +9,4% | +23,2% | +44,3% |
| Ticket médio | -46,4% | -23,4% | -9,4% | +9,4% | +23,2% | +44,3% |
| Taxa da plataforma (Pro e Premium) | -44,2% | -22,3% | -8,9% | +8,9% | +22,2% | +42,2% |
| Recorrência (retenção anual → LTV) | -42,9% | -27,3% | -13,0% | +17,6% | +60,0% | +300,0% |
| Custo de processamento GeffinPay | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |

Variação da **margem de contribuição anual**:

| Variável | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Número de clientes | -50,0% | -25,0% | -10,0% | +10,0% | +25,0% | +50,0% |
| Eventos por cliente | -46,6% | -23,3% | -9,3% | +9,3% | +19,0% | +39,0% |
| Participantes por evento | -48,4% | -24,2% | -9,7% | +9,7% | +20,7% | +42,5% |
| Ticket médio | -48,9% | -24,6% | -9,9% | +9,9% | +21,2% | +43,3% |
| Taxa da plataforma (Pro e Premium) | -47,6% | -24,0% | -9,6% | +9,6% | +20,6% | +42,2% |
| Recorrência (retenção anual → LTV) | -42,9% | -27,3% | -13,0% | +17,6% | +60,0% | +300,0% |
| Custo de processamento GeffinPay | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |

Notas:

- **Clientes** é a única alavanca perfeitamente linear.
- **Eventos, participantes e ticket** rendem um pouco menos que proporcionalmente para cima, porque mais clientes cruzam o equilíbrio e migram para o Premium; para baixo, o mínimo de R$ 0,99 amortece um pouco a queda do ticket.
- **Taxa da plataforma** move menos que 1:1 porque mensalidade e antecipação não mudam.
- **Recorrência** (retenção → LTV) é não linear: subir de 60% para 90% multiplica o LTV por 4. Não afeta a receita do ano corrente, afeta o valor acumulado da base.
- **Processamento** não afeta a receita da plataforma (repasse ao custo), mas afeta o preço para o comprador: +50% no Pix leva um ingresso de R$ 80 de R$ 86,41 para R$ 87,66, o que pode reduzir a conversão (não modelada).

## 14. Riscos

Exposição quantificada nos cenários:

| Cenário | GMV/mês | Capital de giro se cartão liquidar em D+30 | Receita que o Premium deixa de cobrar/mês | % da receita potencial |
| --- | ---: | ---: | ---: | ---: |
| 1. Conservador | R$ 253.200 | R$ 97.060 | R$ 2.179 | 17% |
| 2. Inicial | R$ 1,26 mi | R$ 482.904 | R$ 16.076 | 26% |
| 3. Base | R$ 4,83 mi | R$ 1,85 mi | R$ 62.939 | 26% |
| 4. Crescimento | R$ 14,67 mi | R$ 5,62 mi | R$ 190.315 | 26% |
| 5. Escala | R$ 49,07 mi | R$ 18,81 mi | R$ 629.394 | 26% |

A coluna de capital de giro supõe 50% do GMV no cartão, repassado em D+7 e liquidado pelo GeffinPay em D+30 (23 dias financiados). No parcelado liquidado por parcela, o valor é maior.

| Risco | Premissa → impacto potencial → indicador |
| --- | --- |
| Dependência de grandes eventos | Poucos C/D geram 50% a 84% da receita → um evento adiado ou um cliente perdido derruba o mês → **% da receita dos 10 maiores clientes; receita por cliente mês a mês** |
| Canibalização pelo Premium | Clientes acima de R$ 24.850/mês migram → ~26% da receita potencial deixa de ser cobrada → **nº de migrações; GMV médio dos assinantes; receita Pro "perdida" por migração** |
| Entra e sai do Premium mensal | Produtores sazonais assinam só no mês de pico → mensalidade quase não entra e a taxa cai → **assinaturas Premium com duração ≤ 3 meses** |
| Baixa recorrência | Cliente de 1 evento/ano gera ~R$ 1 mil/ano → é preciso 12× mais clientes que no caso mensal → **eventos por cliente/ano; % de clientes que criam a 2ª edição ("criar próxima edição")** |
| Ticket muito baixo | Abaixo de R$ 20,20, receita fixa de R$ 0,99 e processamento acima de 10% do GMV → perde para Doity/e-Inscrição no Pix → **distribuição dos tickets; % de pedidos Pix abaixo de R$ 30** |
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

| Cenário | Clientes ativos | Eventos | Inscritos | GMV | Receita bruta | Tributos | Receita líquida | Custos variáveis | Margem contrib. (= teto de custo fixo) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 18 | 3.717 | R$ 253.200 | R$ 10.309 | R$ 892 | R$ 9.417 | R$ 861 | R$ 8.556 |
| 2. Inicial | 96 | 52 | 14.975 | R$ 1,26 mi | R$ 45.908 | R$ 3.971 | R$ 41.937 | R$ 3.231 | R$ 38.706 |
| 3. Base | 292 | 154 | 52.825 | R$ 4,83 mi | R$ 174.922 | R$ 15.131 | R$ 159.792 | R$ 11.401 | R$ 148.391 |
| 4. Crescimento | 937 | 483 | 161.417 | R$ 14,67 mi | R$ 531.553 | R$ 45.979 | R$ 485.574 | R$ 34.775 | R$ 450.799 |
| 5. Escala | 3.620 | 1.860 | 563.000 | R$ 49,07 mi | R$ 1,78 mi | R$ 154.392 | R$ 1,63 mi | R$ 119.499 | R$ 1,51 mi |

### Anual

| Cenário | Clientes | Eventos | Inscritos | GMV | Receita bruta | Custos (tributos + variáveis) | Margem contrib. | MC % | % mensalidade | % antecipação |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1. Conservador | 35 | 214 | 44.600 | R$ 3,04 mi | R$ 123.704 | R$ 21.037 | R$ 102.667 | 83% | 10% | 4% |
| 2. Inicial | 96 | 624 | 179.700 | R$ 15,12 mi | R$ 550.891 | R$ 86.419 | R$ 464.472 | 84% | 6% | 4% |
| 3. Base | 292 | 1.842 | 633.900 | R$ 58,02 mi | R$ 2,10 mi | R$ 318.378 | R$ 1,78 mi | 85% | 6% | 4% |
| 4. Crescimento | 937 | 5.800 | 1.937.000 | R$ 176,08 mi | R$ 6,38 mi | R$ 969.056 | R$ 5,41 mi | 85% | 6% | 4% |
| 5. Escala | 3.620 | 22.320 | 6.756.000 | R$ 588,84 mi | R$ 21,42 mi | R$ 3,29 mi | R$ 18,13 mi | 85% | 6% | 4% |

Resultado operacional = margem de contribuição − custos fixos. Como os custos fixos não foram informados, a última coluna da tabela mensal é o **máximo de custo fixo que cada cenário cobre** sem prejuízo. Exemplo: com uma estrutura fixa de R$ 150 mil/mês, o equilíbrio fica próximo do cenário Base.

## 16. Conclusão

### O que precisa acontecer em cada estágio (mix do cenário Base)

| Meta | Clientes (mix Base) | …dos quais grandes + corporativos | Eventos/mês | Ingressos pagos/mês | GMV/mês | Margem contrib./mês |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| R$ 10 mil/mês | 17 | 1 | 9 | 2.531 | R$ 276.408 | R$ 8.483 |
| R$ 50 mil/mês | 83 | 3 | 44 | 12.653 | R$ 1,38 mi | R$ 42.416 |
| R$ 100 mil/mês | 167 | 7 | 88 | 25.306 | R$ 2,76 mi | R$ 84.832 |
| R$ 500 mil/mês | 835 | 34 | 439 | 126.532 | R$ 13,82 mi | R$ 424.162 |
| R$ 1 milhão/mês | 1.669 | 69 | 878 | 253.065 | R$ 27,64 mi | R$ 848.324 |

| Meta | O que precisa ser verdade |
| --- | --- |
| R$ 10 mil/mês | ~R$ 280 mil de GMV/mês. Alcançável com ~17 clientes do mix, ou 10 médios, ou 1 grande. Fase de provar que o produto funciona em eventos reais |
| R$ 50 mil/mês | ~R$ 1,4 mi de GMV/mês, ~80 clientes com 3 grandes/corporativos. Exige recorrência comprovada (2ª edição na plataforma) |
| R$ 100 mil/mês | ~R$ 2,8 mi de GMV/mês, ~170 clientes, ~90 eventos/mês. Exige canal de aquisição repetível para médios e ao menos alguns grandes |
| R$ 500 mil/mês | ~R$ 14 mi de GMV/mês, ~840 clientes, ~35 grandes/corporativos. Exige venda consultiva, Enterprise definido e capital de giro resolvido |
| R$ 1 milhão/mês | ~R$ 28 mi de GMV/mês e ~250 mil ingressos pagos/mês (~4% dos ingressos que a Sympla declara vender, 190 mil/dia [REF]), ~1.700 clientes. Exige retenção alta e taxa defendida contra pressão dos grandes |

### Respostas

1. **Principal variável:** o **GMV** (ingressos pagos × ticket). Acima de R$ 20,20, a receita é GMV × take rate, e o take rate é quase fixo (4,9% no Pro, ~3% nos grandes). Número de ingressos só importa isoladamente abaixo de R$ 20,20.
2. **Quantidade de clientes ou volume por cliente:** **volume por cliente.** Um grande produtor equivale a ~300 pequenos. A quantidade de clientes dá estabilidade e reduz concentração, mas não move a receita sozinha: 1.000 pequenos geram menos que 10 grandes.
3. **Recorrência:** muda muito. De 1 para 12 eventos/ano, a receita por cliente sobe 12× e o número de clientes necessários cai 12×. Com retenção de 85% em vez de 30%, o LTV sobe ~4,7×. O freio é o Premium: acima de R$ 24.850/mês o cliente mais fiel paga proporcionalmente menos.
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
