# Modelo de negócios — plataforma de eventos e ingressos

27/set/2026 · Base: "Análise competitiva — plataformas de eventos e ingressos (BR).md"

## 1. Resumo

Plataforma self-service de venda de ingressos e inscrições que trata cada evento como **uma edição de um relacionamento contínuo**, não como uma venda isolada. O produtor termina o evento com uma base viva (CRM com histórico de compra e presença), vende a próxima edição primeiro para quem já foi, paga promoters e sócios automaticamente via split e recebe em D+7 sem precisar pedir.

- **Tese:** vender ingresso virou commodity; o que falta no mercado é relacionamento com o público entre edições, dinheiro rápido e transparente e comissões pagas sozinhas (seções 4 e 6 da análise).
- **Gateway único:** GeffinPay (Pix, boleto, cartão à vista e parcelado 2x–6x, Pix recorrente e split).
- **Cobrança:** grátis para eventos gratuitos; **Pro com taxa única de 6,9%**, processamento incluso, mínimo de **R$ 2,99 por pedido** (não por ingresso); **Premium** com mensalidade, taxa única de 5,9% e white label; Enterprise sob consulta.
- **Regra de custo:** as taxas atuais do GeffinPay são fixas até a plataforma ter volume para renegociar. Todo preço deste documento cobre o gateway atual em qualquer forma de pagamento, sem subsídio.
- **Estratégia de volume:** entrar primeiro onde já somos os mais baratos (ingressos a partir de ~R$ 38, compras em grupo, eventos anuais e gratuitos) e reduzir o mínimo quando o Pix for renegociado (seção 6.4).
- **Loja do produtor:** papelaria, brindes e personalizados (crachás, blocos, canetas, canecas, bonés, camisetas) de fornecedores cadastrados, com arte enviada pelo produtor e entrega do fornecedor direto ao produtor. A plataforma só intermedeia e cobra **comissão de intermediação (markup) sobre o preço do fornecedor**. É a primeira receita que também vem de eventos gratuitos.
- **Fora do escopo por decisão:** app do comprador, marketplace de descoberta, API/webhooks/integrações, WhatsApp.

## 2. Decisões já tomadas

| Decisão | Definição | Consequência no modelo |
| --- | --- | --- |
| Gateway | GeffinPay, exclusivo, com as taxas atuais como regra | Preços cobrem o custo atual (Pix R$ 2,49 fixo); redução de preço só após renegociação por volume |
| CRM pós-evento | Base única do produtor entre eventos e edições | Centro da proposta de valor; resolve o "começar do zero" no ano seguinte |
| App do comprador | Não haverá | Tudo do comprador é web responsivo (área do pedido por link mágico); check-in e PDV da equipe em PWA |
| Integrações | Sem API pública, sem webhooks, sem Zapier/Pluga | Pixel/GA4 entram como script no checkout, não como integração |
| Marketplace | Não haverá | Produtor traz a demanda; a plataforma ajuda a **reter** essa demanda (CRM, pré-venda) |
| Repasse | D+7 após a compra (fim do prazo de arrependimento do art. 49 do CDC) | Reembolsos de arrependimento saem antes do repasse; antecipação paga para quem quer antes |
| Promoters | Comissionados por evento, pagos via split do GeffinPay | Comissão cai na conta do promoter no mesmo D+7, sem planilha |
| Pix recorrente | Ingresso parcelado no Pix, como o boleto parcelado da e-Inscrição | Atende público sem cartão ou sem limite |
| Checkout | Checkout próprio + checkout embutido (script JS no site do produtor) | Venda no site do produtor sem integração por API |
| CFP | Chamada de palestrantes integrada ao evento | Substitui o Google Forms separado |
| Painel do patrocinador | Área própria para o patrocinador | Patrocínio mensurável para eventos médios |
| Planos | Grátis (eventos gratuitos), Pro, Premium (com white label) + Enterprise | Detalhe na seção 5 |
| Anti no-show | Lembretes escalonados por e-mail + score de presença no CRM | Detalhe na seção 8.2 |
| Loja de papelaria e personalizados | Fornecedores e produtos cadastrados pelo admin; produtor compra, envia a arte, fornecedor produz e envia ao produtor em prazo negociado para entrega no check-in; plataforma só intermedeia e cobra comissão (markup) sobre o preço do fornecedor | Detalhe na seção 8.14. Não é marketplace de eventos: é um catálogo B2B curado para o produtor. A plataforma não revende, não fabrica e não envia produtos |

**Itens aprovados na rodada de perguntas:** core de venda, ingresso caravana, check-in QR web (PWA), certificados, lembretes escalonados, score de presença, recuperação de carrinho, lista de espera, Pixel/GA4/UTM, simulador de custo, antecipação paga, split para coprodutores, NPS, pré-venda para a base, importação de base (CSV), séries e passes, upsell, transferência de titularidade, cortesias e lista VIP, venda na porta (PDV web), equipe com papéis, leads do patrocinador, IA de apoio, assentos marcados, Enterprise. Na loja do produtor: pagamento por checkout ou saldo de vendas, saque do fornecedor liberado após o rastreio, aprovação de novos produtos pelo admin, frete por tabela do fornecedor, prova digital, crachás nominais automáticos, upsell sob demanda ao participante e rastreio no painel.

**Itens recusados:** regras de taxa por estado/município embutidas, reconfirmação de presença com liberação de vaga, caução em evento gratuito, WhatsApp nativo, taxa sobre comissões de promoter, proteção de pedido, venda de cotas de patrocínio pela plataforma, tarifa por repasse.

> Observação: a configuração automática de taxa por estado foi recusada, mas as leis de AC, RR, ES, RJ e Fortaleza continuam valendo. O produtor precisa poder escolher "absorver a taxa" (já previsto no core) e ser avisado disso no termo de uso.

## 3. Público-alvo

| Segmento | Dor principal | O que resolve para ele |
| --- | --- | --- |
| Eventos anuais e recorrentes (congressos, conferências, festivais, retiros) | A base da edição anterior não é usada; cada ano recomeça do zero | CRM, pré-venda para a base, importação de CSV, score de presença |
| Comunidades e meetups (tecnologia, corrida, igrejas) | Eventos gratuitos com muito no-show; palestrantes via formulário externo | Grátis para gratuitos, lembretes, score, CFP, certificados |
| Festas, shows médios e formaturas | Promoters controlados em planilha e pagos à mão | Promoters com link, ranking e comissão via split |
| Coproduções e casas pequenas | Divisão manual entre sócios; dinheiro só após o evento | Split para coprodutores, repasse D+7, antecipação |
| Grupos e excursões | Descontos de grupo negociados manualmente | Ingresso caravana; mínimo cobrado por pedido, diluído entre os integrantes |
| Produtores com site e marca próprios | Não querem mandar o público para outra marca | Checkout embutido, white label no Premium |

## 4. Resposta aos pontos fracos dos concorrentes

| Ponto fraco mapeado | Onde aparece | Nossa resposta |
| --- | --- | --- |
| Taxa mínima pune ingresso barato (19% a 39,9% num ingresso de R$ 10) | Sympla, e-Inscrição, Eventiza | Mínimo cobrado **por pedido**, não por ingresso: 4 ingressos de R$ 10 pagam R$ 0,75 cada. No ingresso barato avulso ainda não competimos (Pix a R$ 2,49); meta de redução na seção 6.4 |
| Taxas não públicas ou pouco transparentes | Ingresso.com, Uhuu, BlueTicket, prazos da Eventiza e e-Inscrição | Tabela pública; taxa única com processamento incluso, igual em Pix, boleto e cartão até 6x; simulador de custo antes de publicar |
| Dinheiro só após o evento ou antecipação a 3,49% | Sympla | Repasse automático em D+7 da compra, mesmo antes do evento; antecipação para D+1 por 1,99% |
| Cartão liberado só em 14 dias | Doity | Cartão também em D+7 (premissa a validar com o GeffinPay, seção 12) |
| Tarifa de repasse fora dos grandes bancos | Sympla (R$ 7,50) | Repasse grátis para qualquer banco |
| Sem CRM nativo; comprador "pertence" ao marketplace | Sympla, Doity, e-Inscrição, Eventiza, BlueTicket | CRM do produtor com histórico entre edições, segmentos, campanhas e pré-venda |
| Promoter com painel, mas comissão paga à mão | Eventiza, BlueTicket, 4.events | Comissão calculada e liquidada via split no D+7 |
| Split entre sócios não identificado | Todos | Split nativo para coprodutores, casa e parceiros |
| Pós-evento inexistente | Todas exceto 4.events (parcial) | NPS, certificados, pré-venda para a próxima edição |
| Patrocínio mensurável só nos B2B consultivos | Doity (CAEX), 4.events | Painel do patrocinador self-service com leads escaneados |
| Chamada de palestrantes fora da plataforma ou só em módulo sob consulta | Doity (Curadoria), 4.events | CFP integrado com avaliação e geração da programação |
| White label só em venda consultiva | 4.events Completa | White label self-service no Premium, com preço público |
| Recursos-chave só no plano consultivo; +98 funcionalidades pesadas | 4.events | Três planos com preço público; tudo self-service |
| App do comprador mal avaliado (nota 2,6) | BlueTicket | Sem app: ingresso por e-mail e área web; nada para instalar |
| Recuperação de carrinho só em poucas | Eventiza, 4.events | Recuperação de carrinho por e-mail em todos os eventos pagos |
| Boleto parcelado só em uma plataforma | e-Inscrição | Pix recorrente parcelado para quem não tem cartão ou limite |
| IA periférica | Todas | IA de apoio para textos, e-mails e sugestão de preço e lote com base no histórico |

## 5. Planos e preços

### 5.1 Estrutura

| | **Grátis** | **Pro** | **Premium** | **Enterprise** |
| --- | --- | --- | --- | --- |
| Para quem | Eventos gratuitos | Qualquer evento pago | Produtores com volume ou marca própria | Grandes volumes |
| Mensalidade | R$ 0 | R$ 0 | R$ 397/mês (anual) ou R$ 497/mês (mensal) | Sob consulta |
| Taxa por pedido pago | — | **6,9%** do valor do pedido, mínimo **R$ 2,99 por pedido** | **5,9%**, mínimo R$ 2,99 por pedido | Negociada, com piso no custo do gateway |
| Processamento (GeffinPay) | — | Incluso na taxa | Incluso na taxa | Incluso |
| Parcelas extras do Pix recorrente | — | R$ 2,49 por parcela a partir da 2ª, pagas pelo comprador | Idem | Idem |
| Quem paga a taxa | — | Produtor escolhe: repassa ao comprador ou absorve | Idem | Idem |
| Repasse | — | D+7 da compra, grátis, qualquer banco | Idem | Idem ou negociado |
| Antecipação para D+1 | — | 1,99% sobre o valor antecipado | 1,49% | Negociada |

Grátis e Pro não são cadastros diferentes: toda conta publica eventos gratuitos sem custo e passa a pagar a taxa Pro assim que vende o primeiro ingresso pago. O Premium é uma assinatura opcional. **Ponto de equilíbrio do Premium:** R$ 397 ÷ 1 p.p. = **R$ 39.700 vendidos por mês**; acima disso ele sai mais barato que o Pro só pela taxa. Abaixo disso, quem assina paga pelos recursos (white label, assentos, leads). O desconto de taxa do Premium é pequeno porque o cartão parcelado já custa 4,49% + R$ 0,49; ele cresce quando o gateway for renegociado.

### 5.2 Recursos por plano

| Recurso | Grátis | Pro | Premium |
| --- | --- | --- | --- |
| Core de venda (página, tipos, lotes automáticos, cupons, meia-entrada, formulário) | ✅ | ✅ | ✅ |
| Ingresso caravana | ✅ | ✅ | ✅ |
| Checkout próprio | ✅ | ✅ | ✅ sem marca da plataforma |
| Checkout embutido (script JS) | ✅ com "powered by" | ✅ com "powered by" | ✅ sem marca |
| Pix, boleto, cartão à vista e 2x–6x | — | ✅ | ✅ |
| Pix recorrente parcelado | — | ✅ | ✅ |
| Check-in QR (PWA, offline) | ✅ | ✅ | ✅ |
| Venda na porta (PDV web) | — | ✅ | ✅ |
| Certificados automáticos | ✅ | ✅ | ✅ |
| Lista de espera | ✅ | ✅ | ✅ |
| Lembretes escalonados por e-mail | ✅ | ✅ | ✅ |
| Recuperação de carrinho por e-mail | — | ✅ | ✅ |
| Pixel Meta, GA4, UTM | ✅ | ✅ | ✅ |
| Transferência de titularidade | ✅ | ✅ | ✅ |
| Cortesias e lista VIP | ✅ | ✅ | ✅ |
| Upsell no checkout | — | ✅ | ✅ |
| Loja de papelaria e personalizados (inclui crachás nominais e prova digital) | ✅ | ✅ | ✅ |
| Upsell sob demanda com produto do fornecedor | — | ✅ | ✅ |
| Séries e passes | ✅ (gratuitos) | ✅ | ✅ |
| Assentos marcados | — | — | ✅ |
| CRM: base, histórico, tags, segmentos, exportação | ✅ | ✅ | ✅ |
| CRM: score de presença | ✅ | ✅ | ✅ |
| CRM: importação de base (CSV) | ✅ | ✅ | ✅ |
| CRM: campanhas de e-mail | 2 mil envios/mês | 10 mil envios/mês | 50 mil envios/mês |
| CRM: pré-venda para a base | — | ✅ | ✅ |
| NPS pós-evento | ✅ | ✅ | ✅ |
| Promoters com comissão via split | — | ✅ | ✅ |
| Split para coprodutores | — | Até 2 recebedores por evento | Ilimitado |
| Simulador de custo | — | ✅ | ✅ |
| CFP (chamada de palestrantes) | ✅ | ✅ | ✅ |
| Painel do patrocinador | Página e métricas de exposição | Página e métricas de exposição | + coleta de leads por QR e relatório automático |
| Equipe com papéis | 2 usuários | 5 usuários | Ilimitado |
| IA de apoio | 20 usos/mês | 100 usos/mês | Ilimitado (uso justo) |
| White label (domínio próprio, cores, remetente de e-mail próprio, sem marca da plataforma) | — | — | ✅ |
| Suporte | E-mail | E-mail + chat | Prioritário, com plantão no dia do evento |

Por que cada recurso fica onde está: o Grátis precisa ser generoso porque é a porta de entrada das comunidades, que depois fazem eventos pagos. O Pro concentra o que gera receita transacional (pagamentos, promoters, upsell). O Premium reúne o que custa caro de operar (assentos, leads, IA ilimitada) ou vale muito para quem tem marca (white label). Limites de e-mail e IA são sugestões iniciais; ajustar com o custo real após os primeiros meses.

## 6. Custos do gateway e economia por ingresso

### 6.1 Tabela GeffinPay

| Forma de pagamento | Taxa | Tipo |
| --- | --- | --- |
| Pix | R$ 2,49 | Fixa por transação |
| Boleto | R$ 2,49 | Fixa por transação |
| Crédito à vista | R$ 0,49 + 3,99% | Fixa + percentual sobre o total |
| Crédito parcelado (2x a 6x) | R$ 0,49 + 4,49% | Fixa + percentual sobre o total |

### 6.2 Como a cobrança é montada

1. **Taxa única da plataforma:** percentual do plano sobre o valor do pedido (ingressos + upsell), **com o processamento do GeffinPay incluso**.
2. **Mínimo por pedido, não por ingresso:** R$ 2,99. É o custo do Pix (R$ 2,49) + R$ 0,50 de margem. Pedidos com vários ingressos dividem esse mínimo.
3. **Mesma taxa em qualquer forma de pagamento** (Pix, boleto, cartão à vista, cartão 2x–6x). A plataforma absorve a diferença entre os meios.
4. **Pix recorrente:** a 1ª parcela está coberta pela taxa; cada parcela extra custa R$ 2,49 (custo do gateway, sem margem), mostrado no checkout.
5. O produtor escolhe repassar a taxa ao comprador ou absorvê-la.

O Pro passa a cobrar 6,9% a partir de R$ 43,33 por pedido; abaixo disso vale o mínimo. No Premium, a partir de R$ 50,68.

### 6.3 Economia por pedido (Pro, taxa repassada)

| Pedido | Taxa | Comprador paga por ingresso | Margem no Pix | Margem cartão à vista | Margem cartão 2x–6x |
| --- | --- | --- | --- | --- | --- |
| 1 × R$ 10 | R$ 2,99 (29,9%) | R$ 12,99 | R$ 0,50 | R$ 1,98 | R$ 1,92 |
| 4 × R$ 10 | R$ 2,99 (7,5%) | R$ 10,75 | R$ 0,50 | R$ 0,78 | R$ 0,57 |
| 1 × R$ 30 | R$ 2,99 (10,0%) | R$ 32,99 | R$ 0,50 | R$ 1,18 | R$ 1,02 |
| 2 × R$ 30 | R$ 4,14 (6,9%) | R$ 32,07 | R$ 1,65 | R$ 1,09 | R$ 0,77 |
| 1 × R$ 60 | R$ 4,14 (6,9%) | R$ 64,14 | R$ 1,65 | R$ 1,09 | R$ 0,77 |
| 1 × R$ 100 | R$ 6,90 (6,9%) | R$ 106,90 | R$ 4,41 | R$ 2,14 | R$ 1,61 |
| 1 × R$ 300 | R$ 20,70 (6,9%) | R$ 320,70 | R$ 18,21 | R$ 7,41 | R$ 5,81 |

Margem = taxa − custo do GeffinPay no pedido. **Pior caso do Pro:** R$ 0,42 no cartão parcelado, num pedido de ~R$ 43; nunca negativa. No Premium, o pior caso é R$ 0,09 (cartão parcelado, pedido de ~R$ 51); a mensalidade cobre essa faixa.

- **Pix é o meio mais caro para a plataforma em pedidos baratos e o mais lucrativo em pedidos caros.** Acima de ~R$ 50, cada Pix rende mais que cartão.
- **Compra em grupo é o melhor cenário para o comprador:** 4 ingressos de R$ 10 saem a R$ 10,75 cada, abaixo de todos os concorrentes com taxa pública. Caravana e compra múltipla viram argumento de venda.
- **"Até 6x pelo mesmo preço":** o comprador paga igual à vista ou parcelado. Nenhum concorrente com taxa pública anuncia isso.
- **Pix recorrente:** ingresso de R$ 300 em 6x custa R$ 333,15 (6 parcelas de R$ 55,52), contra R$ 320,70 no cartão 6x. É a opção para quem não tem cartão ou limite, não a mais barata. Sugestão: parcela mínima de R$ 50, para o custo das parcelas extras não passar de ~5%.

### 6.4 Estratégia de volume e redução de preço

As taxas do GeffinPay são regra até a plataforma ter volume para renegociar. O plano para chegar lá sem subsidiar:

**1. Entrar primeiro onde já somos os mais baratos**

| Onde já ganhamos | Por quê |
| --- | --- |
| Ingressos a partir de ~R$ 38 (1 por pedido) | 6,9% abaixo de e-Inscrição (7,9%), Eventiza (8,5%), Doity (10%) e Sympla (10% + processamento) |
| Compras em grupo e caravanas | Mínimo por pedido, não por ingresso |
| Eventos gratuitos | Sem custo de gateway; entrada da comunidade que depois faz eventos pagos |
| Eventos anuais e de conhecimento (congressos, conferências, retiros) | Ticket médio alto; o CRM, o CFP e o patrocinador pesam mais que o preço |
| Ingressos parcelados | Mesma taxa em até 6x |

Onde não competir por preço agora: festas e eventos com ingresso de R$ 10–R$ 30 vendido um a um no Pix. Para esse público, a mensagem é compra em grupo, promoters e CRM, não taxa.

**2. Metas de renegociação**

Definir com o GeffinPay a meta de volume mensal (GMV) que libera cada faixa de Pix. A regra de preço acompanha o custo: mínimo = Pix + R$ 0,50, mas nunca abaixo de R$ 1,69, piso abaixo do qual o cartão parcelado dá prejuízo com as taxas de cartão atuais:

| Custo do Pix negociado | Mínimo por pedido | 1 ingresso de R$ 10 | 1 ingresso de R$ 30 |
| --- | --- | --- | --- |
| R$ 2,49 (hoje) | R$ 2,99 | R$ 12,99 | R$ 32,99 |
| R$ 1,49 | R$ 1,99 | R$ 11,99 | R$ 32,07 |
| R$ 0,99 | R$ 1,69 | R$ 11,69 | R$ 32,07 |

Com o Pix a R$ 0,99, ficamos abaixo de e-Inscrição, Eventiza e Sympla em todas as faixas; só a Doity segue mais barata no ingresso de R$ 10 avulso (R$ 11,00). Renegociar o cartão baixa o piso de R$ 1,69 e abre espaço para aumentar o desconto do Premium.

**3. Compromisso público de repasse** (sugestão)

Publicar que toda redução de custo do gateway vira redução do mínimo para todos os produtores. Transforma o crescimento em argumento de venda e diferencia de concorrentes que não publicam taxas.

## 7. Fontes de receita

| Fonte | Como funciona | Peso esperado |
| --- | --- | --- |
| Taxa única Pro | 6,9% do pedido pago (ingressos + upsell), processamento incluso, mínimo R$ 2,99 por pedido | Principal |
| Assinatura Premium | R$ 397–497/mês + 5,9% por pedido | Segunda maior; receita recorrente e previsível |
| Antecipação | 1,99% (Pro) ou 1,49% (Premium) para receber em D+1 | Complementar; margem alta, risco baixo por ser só 6 dias |
| Enterprise | Contratos negociados para grandes volumes | Pontual |
| Loja de papelaria e personalizados | Comissão de intermediação (markup) sobre o preço do fornecedor, por produto; frete sem markup | Complementar no início; cresce com o número de eventos, inclusive gratuitos |

Receitas avaliadas e recusadas: taxa sobre comissões de promoter, proteção de pedido, intermediação de cotas de patrocínio, tarifa por repasse, marketplace e publicidade.

**Custos variáveis a acompanhar:** custo do GeffinPay por pedido (incluso na taxa; pior caso na seção 6.3), envio de e-mail (lembretes, campanhas, recuperação), uso de IA, armazenamento de materiais do CFP, suporte no dia do evento e taxa de serviço devolvida em reembolsos de arrependimento (seção 9.8).

## 8. Módulos e regras de negócio

### 8.1 CRM do produtor

O objetivo é que a edição seguinte comece com a base da anterior, e não do zero.

- **Contato único por produtor**, chave por e-mail e CPF, somando todos os eventos e edições.
- **Perfil:** eventos comprados, ingressos e valores, presença (check-in sim/não), score de presença, NPS dado, origem (promoter, UTM, cupom), tags, caravana, palestrante/patrocinador quando aplicável.
- **Segmentos** salvos por filtro (ex.: "foi em 2025 e deu NPS ≥ 9", "comprou e não compareceu", "abandonou carrinho").
- **Campanhas de e-mail** para segmentos, com limites por plano.
- **Pré-venda para a base:** lote exclusivo liberado só para um segmento (ex.: participantes da edição anterior), com link ou cupom individual, antes da abertura geral.
- **Importação de CSV** de edições feitas em outras plataformas (Sympla, Doity etc.), com mapeamento de colunas e marcação da edição de origem.
- **Exportação** a qualquer momento: a base é do produtor.
- **LGPD:** consentimento de comunicação coletado no checkout; descadastro em todo e-mail; base importada exige que o produtor declare ter a base legal para uso; exclusão a pedido do titular.

### 8.2 Estratégia anti no-show

Meta: aumentar a taxa de comparecimento, principalmente em eventos gratuitos, onde o no-show é maior. A taxa de comparecimento (check-ins ÷ ingressos emitidos) aparece no painel de cada evento e no relatório pós-evento.

| Momento | Ação | Recurso |
| --- | --- | --- |
| Compra | E-mail com ingresso, botão "adicionar ao calendário" (Google/Apple/Outlook), endereço e mapa | Lembretes |
| D-7 | Lembrete com programação e como chegar | Lembretes |
| D-1 | Lembrete com QR do ingresso, horário de abertura e dica de acesso | Lembretes |
| H-3 | Lembrete curto com QR e endereço | Lembretes |
| Qualquer momento | Quem não pode ir transfere o ingresso a outra pessoa pela área do pedido | Transferência de titularidade |
| Esgotado | Interessados entram na lista de espera; vagas de cancelamentos e reembolsos vão para ela | Lista de espera |
| Venda da próxima edição | Produtor pode dar pré-venda ou lote exclusivo para quem tem score alto | Score + pré-venda |
| Evento gratuito com lotação | Painel sugere quantas inscrições liberar além da capacidade com base no score médio do público (overbooking sugerido, decisão do produtor) | Score |
| Pós-evento | Certificado emitido só para quem fez check-in, o que valoriza a presença em eventos de conteúdo | Certificados |

**Score de presença:** percentual de eventos em que a pessoa fez check-in, entre os que ela se inscreveu com aquele produtor, com peso maior para eventos recentes. Escopo por produtor (um produtor não vê o score formado em eventos de outro).

### 8.3 Ingressos e venda

- **Core:** tipos de ingresso (pago, gratuito, meia-entrada), lotes com virada automática por data ou quantidade, capacidade por tipo e total, cupons (percentual ou valor, com limite de uso), formulário personalizado por tipo.
- **Caravana:** tipo de ingresso com **mínimo de participantes** e **desconto específico em percentual ou em reais**, definido pelo produtor. O líder da caravana compra pelo menos o mínimo num único pedido (Pix, cartão, boleto ou Pix recorrente) e nomeia os integrantes na hora ou depois, por link de convite, até um prazo definido pelo produtor. Integrantes não nomeados no prazo recebem o nome do líder. O pedido único concentra o processamento e reduz o custo por pessoa.
- **Séries e passes:** evento em série (ex.: meetup mensal) com página única; passe que dá acesso a várias edições, pago à vista, parcelado no cartão ou em Pix recorrente.
- **Upsell:** produtos no checkout (camiseta, kit, estacionamento), com estoque próprio. A taxa de serviço incide sobre eles.
- **Cortesias e lista VIP:** ingressos nominais sem pagamento, emitidos pelo produtor, contando no estoque. Sem taxa.
- **Transferência de titularidade:** pela área do pedido, até um prazo definido pelo produtor; o QR antigo é invalidado.
- **Assentos marcados (Premium):** editor de mapa com setores e lugares; escolha do lugar no checkout; lugar reservado por 10 minutos durante o pagamento.

### 8.4 Checkout

- **Checkout próprio:** uma página, sem cadastro obrigatório, com total por forma de pagamento visível, reserva de estoque por tempo limitado e ingresso por e-mail na confirmação.
- **Checkout embutido:** o produtor copia um script JS e um botão; o checkout abre como modal no site dele, com o mesmo pagamento e segurança do checkout próprio (formulário de cartão servido pelo domínio da plataforma, sem dado sensível passando pelo site do produtor). Pixel e GA4 disparam nos dois.
- **Formas de pagamento:** Pix, boleto (até D-3 do evento, por causa da compensação), cartão à vista e 2x–6x, Pix recorrente.
- **Recuperação de carrinho:** quem preencheu e-mail e não pagou recebe e-mail em 1 h e em 24 h com link para retomar, respeitando lote e estoque. Se o lote virou, o e-mail avisa o novo preço.

### 8.5 Pix recorrente (ingresso parcelado)

- Produtor ativa por tipo de ingresso e define o número máximo de parcelas.
- A **última parcela precisa vencer até D-3 do evento**; o número de parcelas disponível diminui conforme o evento se aproxima.
- O ingresso é emitido com status **"em pagamento"** após a 1ª parcela. O QR só valida no check-in quando o pedido está quitado.
- Parcela atrasada: lembretes por e-mail; depois de X dias (definido pelo produtor) o ingresso é cancelado e a política de devolução do produtor, exibida no checkout, é aplicada.
- Custo: a 1ª parcela está coberta pela taxa única; cada parcela extra acrescenta R$ 2,49 ao total do comprador, exibido no checkout. Parcela mínima sugerida: R$ 50.
- Repasse de cada parcela em D+7 do pagamento dela, com split de promoters e coprodutores aplicado parcela a parcela.

### 8.6 Promoters

- Produtor convida o promoter por e-mail e define a comissão **por evento**: percentual ou valor fixo por ingresso, por tipo de ingresso.
- O promoter faz o cadastro de recebedor no GeffinPay (dados e conta bancária) pelo convite.
- Cada promoter recebe link e cupom próprios; a venda é atribuída ao último link ou ao cupom usado.
- A comissão sai da parte do produtor e é liquidada **via split, em D+7**, junto com o repasse. Em reembolso, a comissão daquele pedido é estornada.
- Painel do promoter: link, cupom, vendas, comissão a receber e recebida, ranking do evento.

### 8.7 Split para coprodutores

- Produtor cadastra recebedores (sócios, casa, parceiros) por evento, com percentual sobre o líquido.
- Ordem do cálculo: valor pago − taxa da plataforma (processamento incluso) − comissões de promoter = líquido, dividido entre produtor e coprodutores.
- Cada recebedor vê só o próprio extrato do evento.

### 8.8 Financeiro

- **Repasse automático em D+7 da compra** para a conta cadastrada, sem tarifa, qualquer banco.
- **Antecipação:** produtor pede D+1 sobre o saldo em trânsito, com taxa do plano; até 80% do saldo, com 20% retidos até o D+7 para cobrir reembolsos.
- **Reembolsos:** até o D+7, o comprador pede pela área do pedido e recebe tudo o que pagou (arrependimento, art. 49 do CDC), sem tocar no produtor. Depois do D+7, a política é do produtor e o valor sai do saldo dele.
- **Chargeback:** debitado do saldo do produtor do evento; se não houver saldo, compensado nos repasses seguintes.
- **Simulador de custo:** antes de publicar, mostra por ingresso quanto o comprador paga e quanto o produtor recebe em cada forma de pagamento, repassando ou absorvendo, já com comissões e split.
- **Borderô do evento:** vendas, taxas, processamento, comissões, split, reembolsos e repasses num só relatório exportável.

### 8.9 Check-in e venda na porta (PWA da equipe)

- Web app instalável no celular, sem loja de apps. Baixa a lista de ingressos do evento e funciona **offline**, sincronizando quando a conexão volta.
- Leitura do QR pela câmera, busca por nome/CPF, alerta de ingresso já usado, pendente (Pix recorrente) ou transferido.
- **Venda na porta:** a equipe vende no mesmo estoque; o comprador paga por Pix (QR na tela) ou cartão (link no celular dele). Exige conexão no momento da venda.
- Permissões pelo papel da equipe (seção 8.13).

### 8.10 CFP — chamada de palestrantes

- Produtor cria a chamada no próprio evento: prazo, trilhas, formatos (palestra, workshop, painel), campos do formulário, limite de propostas por pessoa.
- Página pública de submissão com o visual do evento. Palestrante cria conta por e-mail, submete, edita até o prazo e acompanha o status.
- Avaliação: produtor convida avaliadores; nota por critério, comentários e opção de avaliação cega (sem nome do autor).
- Decisão (aprovada, lista de espera, recusada) com e-mail automático. Aprovados confirmam participação e enviam bio, foto e material.
- Aprovados viram **palestrantes** do evento: entram na programação e na página, ganham ingresso de palestrante (cortesia) e certificado de palestrante, e passam a constar no CRM.

### 8.11 Painel do patrocinador

- Produtor cadastra patrocinadores e cotas (nome da cota e benefícios; a venda da cota é feita fora da plataforma) e convida o patrocinador por e-mail.
- **Página do patrocinador** no evento (logo, descrição, links, materiais) e logo no site e nos e-mails do evento, conforme a cota.
- **Métricas de exposição (todos os planos):** visitas na página do patrocinador, cliques nos links, aparições em e-mails, cupons do patrocinador usados.
- **Coleta de leads (Premium):** a equipe do patrocinador usa o PWA para escanear o QR do participante no estande. O participante consente no checkout (opção "aceito compartilhar meus dados com patrocinadores que eu visitar"); sem consentimento, o scan registra só a visita.
- **Relatório automático** ao fim do evento, em PDF e CSV, com leads e métricas.

### 8.12 Pós-evento

- NPS automático em D+1 para quem fez check-in, com pergunta aberta; nota vai para o perfil do CRM.
- Certificados emitidos automaticamente para quem fez check-in (participante, palestrante, staff), com código de validação público.
- Relatório pós-evento: vendas, comparecimento, NPS, origem das vendas (promoters, UTM, cupons), métricas de patrocinadores.
- Botão "criar próxima edição": duplica o evento, mantém a página e cria o segmento "participantes da edição anterior" pronto para a pré-venda.

### 8.13 Equipe, IA e white label

- **Papéis:** administrador, financeiro, marketing, check-in e PDV. Cada papel vê só o que precisa; financeiro e split só para administrador e financeiro.
- **IA de apoio:** gera descrição do evento, e-mails de campanha e lembretes a partir de um texto curto; sugere preço e virada de lote com base no histórico do próprio produtor e na velocidade de vendas; resume respostas abertas do NPS.
- **White label (Premium):** domínio próprio para página e checkout, cores e logo, remetente de e-mail do domínio do produtor, sem marca da plataforma no checkout, nos e-mails e no checkout embutido.

### 8.14 Loja de papelaria e personalizados

O produtor compra os itens do evento na própria plataforma: papelaria, brindes e personalizados em geral (crachás, blocos de anotações, canetas, canecas, bonés, camisetas etc.). Ele escolhe o produto, envia a arte, o fornecedor produz e envia direto ao produtor, e a plataforma ganha o markup.

**Papel da plataforma:** só intermediação. A plataforma não revende, não fabrica e não envia produtos. O markup é a **comissão de intermediação** cobrada do produtor. O fornecedor vende o produto e o frete ao produtor e emite a nota deles; a plataforma emite a nota de serviço da comissão.

**Catálogo e cadastro**

- **Fase 1 (lançamento):** o admin da plataforma cadastra os fornecedores, os produtos, o preço de custo e o markup. O fornecedor usa o portal só para atender pedidos (prova, produção, rastreio, extrato).
- **Fase 2:** o fornecedor cadastra os próprios produtos e edita preços de custo e tabela de frete. **O markup é definido só pelo admin**: o fornecedor vê o markup e o preço final, mas não os edita. **Todo produto novo passa pela aprovação do admin** antes de aparecer no catálogo; o admin define o markup na aprovação.
- **Produto:** categoria, fotos, descrição, variações (cor, tamanho, material), quantidade mínima, preço de custo por faixa de quantidade (ex.: 100, 250, 500 unidades), prazo de produção em dias úteis, gabarito de arte para download e formatos de arquivo aceitos.
- **Fornecedor:** dados cadastrais, cadastro de recebedor no GeffinPay (para o split), endereço de origem, tabela de frete e **prazos negociados em contrato**: prova (ex.: até 2 dias úteis), produção e entrega por produto. Esses prazos são compromisso do fornecedor e definem até quando o produtor pode comprar para receber antes do evento.

**Preço**

- **Preço ao produtor = preço de custo do fornecedor × (1 + markup)**, por faixa de quantidade. O catálogo e o checkout mostram o preço final; depois da compra, os documentos fiscais separam produto e frete (fornecedor) e comissão (plataforma).
- Markup definido por produto, com padrão por categoria. Sugestão inicial: papelaria 30–40%, brindes 25–35%, têxteis 20–30%.
- **Piso de markup: 12%.** O markup também paga o GeffinPay do pedido; com 12%, a margem continua positiva mesmo no cartão parcelado (~6,5% do custo).
- **Frete sem markup**, pela tabela do fornecedor (faixa de CEP ou região, valor e prazo), um frete por fornecedor no carrinho.
- Mudança de preço de custo pelo fornecedor (fase 2) não altera pedidos já pagos.
- A taxa única dos ingressos (6,9%) **não** incide sobre a loja: a receita aqui é só o markup.

**Pagamento**

- **Checkout:** Pix, boleto, cartão à vista ou 2x–6x pelo GeffinPay, mesmo preço em qualquer meio.
- **Saldo de vendas:** o produtor usa o saldo em trânsito dos ingressos (até 50%), por transferência interna no GeffinPay. O valor é descontado no repasse D+7. Se reembolsos consumirem o saldo, a diferença é debitada dos repasses seguintes.
- **Split no pagamento, saque bloqueado até o rastreio:** o split do GeffinPay acontece no momento do pagamento (custo + frete para o fornecedor, markup para a plataforma). O valor do fornecedor entra no saldo dele com **saque bloqueado** até ele registrar o código de rastreio do pedido. O custo do gateway sai da parte da plataforma.

**Produção e entrega**

1. Pedido pago → fornecedor recebe a arte.
2. **Prova digital:** fornecedor envia mockup no prazo combinado; produtor aprova ou pede ajuste (até 2 rodadas incluídas). Produção só começa com a prova aprovada.
3. Status no painel e por e-mail: aguardando prova, prova enviada, aprovado, em produção, enviado (com rastreio), entregue.
4. **Entrega ao produtor antes do evento:** o fornecedor envia ao endereço do produtor. O catálogo calcula a **data-limite de compra** de cada produto contando para trás a partir da data do evento:

   `data-limite = data do evento − tempo de entrega (transporte) − tempo de produção − margem de segurança`

   Os tempos de entrega e de produção são os negociados com o fornecedor para aquele produto (a entrega varia pela região do produtor, conforme a tabela de frete). O tempo de produção inclui a prova digital e a aprovação da arte. Margem de segurança sugerida: 3 dias úteis.

   **Badge de prazo (escassez):** todo produto mostra, no card do catálogo e na página do produto, um badge com a data-limite de compra para o evento selecionado. O tom muda conforme o prazo se aproxima, para incentivar o produtor a pedir o quanto antes:

   | Tempo até a data-limite | Badge | Estilo |
   | --- | --- | --- |
   | Mais de 14 dias | "Pedidos disponíveis até 12/out" | Neutro |
   | 7 a 14 dias | "Faltam 10 dias para pedir · até 12/out" | Alerta (amarelo) |
   | 2 a 6 dias | "Últimos 3 dias para pedir · até 12/out" | Urgente (vermelho) |
   | Último dia | "Último dia para pedir: hoje até 23h59" | Urgente (vermelho) |
   | Prazo encerrado | "Prazo encerrado para este evento" | Produto indisponível para o evento |

   O badge usa sempre a data-limite real calculada pela fórmula acima (nunca um prazo artificial), para não quebrar a confiança do produtor. No carrinho e no checkout, o badge aparece de novo em cada item, e o catálogo pode ser ordenado por "prazo mais próximo". Depois dela, o produto fica indisponível para aquele evento, para garantir que o produtor receba a tempo de entregar os itens ao inscrito no check-in.
5. Produtor confirma o recebimento no painel (ou automático após a entrega registrada no rastreio).

**Crachás nominais automáticos**

- O produtor escolhe o modelo de crachá, os campos (nome, empresa, categoria de ingresso, QR do ingresso) e uma **data de corte** da lista.
- Na data de corte, a plataforma gera o arquivo de impressão com os participantes do evento e envia ao fornecedor. O QR impresso serve para o check-in.
- Inscritos depois do corte entram num pedido complementar ou recebem crachá em branco no local.

**Upsell sob demanda ao participante**

- Produtor escolhe um produto do catálogo (ex.: camiseta do evento), envia a arte e define o preço de venda ao participante, que precisa ser maior que o preço da loja.
- O item aparece como upsell no checkout do ingresso, com variações (ex.: tamanhos) e **data de corte de vendas** calculada pelo prazo de produção + frete.
- Na data de corte, a plataforma gera o pedido consolidado ao fornecedor (quantidade por variação), pago automaticamente com o saldo de vendas do evento.
- Se a quantidade mínima do fornecedor não for atingida, o produtor escolhe completar a diferença ou cancelar e reembolsar os participantes.
- Fornecedor envia ao endereço do produtor dentro do prazo negociado; o produtor entrega ao inscrito no check-in. O participante vê o item na área do pedido e a equipe vê no check-in o que entregar (ex.: "camiseta M").
- Receita da plataforma: markup do pedido ao fornecedor + taxa de 6,9% sobre o upsell vendido ao participante.

**Cancelamento e problemas**

- Antes da aprovação da prova: cancelamento com reembolso integral, menos o custo do gateway já pago. Como o saque do fornecedor ainda está bloqueado, a parte dele é estornada do saldo.
- Depois da aprovação: sem cancelamento (item personalizado). O produtor compra como empresa, e a regra fica no termo de uso.
- Defeito ou divergência em relação à prova aprovada: reclamação em até 7 dias após a entrega, com fotos. A plataforma faz a mediação; o fornecedor refaz ou devolve, e a devolução é compensada nos pedidos seguintes dele.
- **Arte é do produtor:** o produtor é responsável pela arte enviada (direitos de uso de logos e imagens), conforme o termo de uso.

**Exemplos de margem (pagamento no Pix)**

| Pedido | Custo do fornecedor | Markup | Preço ao produtor + frete | Margem da plataforma (Pix) | Margem (cartão 6x) |
| --- | --- | --- | --- | --- | --- |
| 200 crachás a R$ 2,50 | R$ 500 | 35% | R$ 675 + R$ 40 | R$ 172,51 | R$ 142,41 |
| 500 canetas a R$ 1,80 | R$ 900 | 30% | R$ 1.170 + R$ 60 | R$ 267,51 | R$ 214,28 |
| 50 canecas a R$ 18 | R$ 900 | 30% | R$ 1.170 + R$ 50 | R$ 267,51 | R$ 214,73 |
| 100 camisetas a R$ 28 | R$ 2.800 | 25% | R$ 3.500 + R$ 90 | R$ 697,51 | R$ 538,32 |

Pagamento com saldo de vendas não passa pelo checkout. A transferência interna no GeffinPay é possível; o custo ainda não é conhecido (seção 12).

## 9. Fluxos

### 9.1 Onboarding do produtor

1. Cadastro com e-mail e senha (ou Google).
2. Dados do produtor (PF ou PJ).
3. Cadastro de recebedor no GeffinPay (KYC, conta bancária). Só exigido antes do primeiro evento pago.
4. Opcional: importar base de outras plataformas (CSV) para o CRM.
5. Criação do primeiro evento (fluxo 9.2).

### 9.2 Criação e publicação do evento

1. Dados básicos: nome, data, local ou online, capacidade (a IA pode sugerir o texto a partir de uma descrição curta).
2. Página: capa, descrição, programação, palestrantes (vindos do CFP ou manuais), patrocinadores.
3. Ingressos: tipos, lotes, meia-entrada, caravana, passes, assentos (Premium), formulário por tipo.
4. Vendas: cupons, upsell, Pix recorrente, prazo de boleto, repassar ou absorver taxa.
5. Simulador de custo: produtor revê quanto o comprador paga e quanto recebe.
6. Parceiros: promoters e comissões, coprodutores e split.
7. Comunicação: lembretes (ativos por padrão), recuperação de carrinho, pixel/GA4.
8. Opcional: pré-venda para segmento do CRM, com data de abertura geral.
9. Publicar. Link público, script do checkout embutido e links de promoters ficam disponíveis.

### 9.3 Compra (checkout próprio ou embutido)

1. Comprador abre a página do evento, o link de um promoter ou o botão no site do produtor (modal).
2. Escolhe ingressos (e lugares, se houver mapa); o estoque fica reservado por 10 minutos.
3. Preenche dados e formulário; aceita termos e, se quiser, comunicação e compartilhamento com patrocinadores.
4. Vê o total por forma de pagamento e escolhe: Pix, boleto, cartão à vista, cartão parcelado ou Pix recorrente.
5. Paga. Se sair sem pagar, entra na recuperação de carrinho.
6. Confirmação: ingresso por e-mail com QR e link para a área do pedido; contato criado ou atualizado no CRM; comissão do promoter registrada; lembretes agendados.

### 9.4 Pix recorrente

1. Comprador escolhe Pix recorrente e o número de parcelas (limitado pela data do evento e pela parcela mínima), vendo o acréscimo de R$ 2,49 por parcela extra.
2. Autoriza a recorrência no app do banco e paga a 1ª parcela.
3. Ingresso emitido com status "em pagamento".
4. Parcelas seguintes cobradas automaticamente; cada uma repassada em D+7 com split.
5. Quitação: status muda para "confirmado" e o QR passa a valer no check-in.
6. Inadimplência: lembretes; após o prazo do produtor, cancelamento e aplicação da política de devolução.

### 9.5 Caravana

1. Produtor cria o tipo caravana com mínimo de pessoas, desconto (% ou R$) e prazo para nomear integrantes.
2. Líder compra pelo menos o mínimo num pedido.
3. Líder preenche os nomes ou envia link de convite para cada integrante preencher os próprios dados.
4. Cada integrante nomeado recebe o próprio ingresso por e-mail e entra no CRM.
5. No prazo, vagas não nomeadas ficam no nome do líder.

### 9.6 Promoter

1. Produtor convida o promoter e define a comissão no evento.
2. Promoter aceita, faz cadastro de recebedor no GeffinPay e recebe link e cupom.
3. Promoter divulga; vendas são atribuídas a ele.
4. Em D+7 de cada venda, o split credita a comissão na conta dele.
5. Promoter acompanha vendas, ranking e extrato no painel.

### 9.7 Repasse e antecipação

```mermaid
flowchart LR
  A[Pagamento confirmado] --> B[Saldo em trânsito]
  B -->|D+7| C[Split GeffinPay]
  B -->|antecipação D+1, até 80%| C
  C --> D[Produtor]
  C --> E[Coprodutores]
  C --> F[Promoters]
  C --> G[Plataforma: taxa de serviço]
```

1. Pagamento confirmado → valor fica em trânsito até D+7.
2. Até o D+7, reembolsos por arrependimento saem desse saldo.
3. Em D+7, o split distribui o valor entre produtor, coprodutores, promoters e plataforma.
4. Antecipação: produtor pede, vê a taxa e o valor líquido, confirma; recebe em D+1 até 80% do saldo; os 20% restantes saem em D+7 descontados os reembolsos.

### 9.8 Reembolso

1. Comprador pede na área do pedido.
2. Até D+7: aprovação automática; devolução integral pelo mesmo meio (Pix ou estorno no cartão); taxa de serviço devolvida; custo do gateway já pago no pedido (ex.: R$ 2,49 no Pix) debitado do saldo do produtor (premissa a validar, seção 12).
3. Depois de D+7: pedido vai ao produtor, que aprova ou recusa pela sua política; valor aprovado sai do saldo dele.
4. Vaga liberada vai para a lista de espera, se houver.

### 9.9 Lista de espera e transferência

1. Evento ou lote esgotado → botão "entrar na lista de espera".
2. Vaga liberada (reembolso, cancelamento, novo lote) → e-mail para os primeiros da fila com link de compra válido por tempo limitado.
3. Transferência: titular informa nome e e-mail do novo participante; o novo recebe o ingresso e o QR antigo é invalidado; o novo contato entra no CRM.

### 9.10 Dia do evento

1. Equipe abre o PWA e baixa a lista antes de chegar ao local.
2. Check-in por QR ou busca por nome/CPF, offline se necessário.
3. Venda na porta pelo mesmo app, quando há conexão.
4. Patrocinadores escaneiam visitantes no estande (Premium).
5. Painel ao vivo mostra comparecimento e entradas por hora.

### 9.11 CFP

1. Produtor abre a chamada e publica a página de submissão.
2. Palestrantes submetem até o prazo.
3. Avaliadores dão notas; produtor vê o ranking.
4. Produtor decide; e-mails automáticos saem.
5. Aprovados confirmam, enviam materiais e ganham ingresso de palestrante.
6. Produtor monta a programação com as palestras aprovadas; a página do evento é atualizada.

### 9.12 Patrocinador

1. Produtor cadastra o patrocinador e a cota e envia o convite.
2. Patrocinador preenche a página (logo, textos, links, materiais).
3. Durante a venda: métricas de exposição em tempo real no painel.
4. No evento: coleta de leads por QR (Premium).
5. Depois: relatório automático em PDF e CSV.

### 9.13 Ciclo anual: de uma edição à próxima

```mermaid
flowchart LR
  A[Edição N: vendas] --> B[Check-in e presença]
  B --> C[NPS e certificados]
  C --> D[CRM: histórico, score, segmentos]
  D --> E[Criar próxima edição]
  E --> F[Pré-venda para a base]
  F --> G[Abertura geral + promoters]
  G --> A
```

1. Vendas, presença e NPS alimentam o perfil de cada participante.
2. "Criar próxima edição" duplica o evento e cria o segmento da edição anterior.
3. Pré-venda exclusiva para a base (priorizando score alto e promotores do NPS).
4. Abertura geral com promoters e embed no site.
5. Base importada de outras plataformas entra no mesmo ciclo desde a primeira edição.

### 9.14 Compra na loja do produtor

```mermaid
flowchart LR
  A[Produtor paga: checkout ou saldo] --> B[Split no pagamento]
  B --> E[Fornecedor: custo + frete, saque bloqueado]
  B --> F[Plataforma: markup]
  E --> C[Prova aprovada e produção]
  C --> D[Fornecedor registra rastreio]
  D --> G[Saque do fornecedor liberado]
  D --> H[Entrega ao produtor antes do evento]
```

1. Produtor abre a loja a partir do evento; vê categorias, preço final por faixa e só os produtos que ainda chegam antes do evento (data-limite de compra).
2. Escolhe produto, variação e quantidade; baixa o gabarito e envia a arte.
3. No carrinho, informa o endereço; o frete de cada fornecedor é calculado pela tabela.
4. Paga pelo checkout ou com o saldo de vendas; o split acontece no pagamento e o saque do fornecedor fica bloqueado.
5. Fornecedor envia a prova; produtor aprova ou pede ajuste.
6. Fornecedor produz, envia ao produtor e registra o rastreio; o saque dele é liberado.
7. Produtor acompanha a entrega no painel, confirma o recebimento e tem 7 dias após a entrega para reclamar.
8. No evento, a equipe entrega os itens aos inscritos no check-in quando for o caso.

### 9.15 Crachás nominais

1. Produtor escolhe o crachá na loja, o modelo, os campos e a data de corte.
2. Paga o pedido estimado pela quantidade atual de inscritos (ajustado na data de corte, com cobrança ou crédito da diferença).
3. Na data de corte, a plataforma gera o arquivo de impressão e envia ao fornecedor com a prova automática.
4. Segue o fluxo 9.14 a partir da prova.

### 9.16 Upsell sob demanda

1. Produtor escolhe o produto, envia a arte, define o preço ao participante e as variações.
2. Participantes compram o item junto com o ingresso até a data de corte.
3. Na data de corte, a plataforma gera o pedido consolidado e paga com o saldo do evento.
4. Quantidade mínima não atingida: produtor completa ou cancela e reembolsa.
5. Fornecedor produz e envia ao produtor; itens são entregues no check-in.

### 9.17 Entrada de fornecedores

1. **Fase 1:** admin cadastra o fornecedor, os produtos, o custo e o markup; convida o fornecedor para o portal.
2. Fornecedor aceita, faz o cadastro de recebedor no GeffinPay e passa a receber pedidos.
3. **Fase 2:** fornecedor cadastra produtos novos, que ficam em **aprovação do admin**; o admin revisa, define o markup e publica.
4. Fornecedor edita custos e frete dos produtos aprovados; o preço final é recalculado com o markup travado pelo admin.

## 10. Telas necessárias

### 10.1 Público e comprador (web responsivo)

| # | Tela | Função |
| --- | --- | --- |
| P1 | Página do evento | Descrição, programação, palestrantes, patrocinadores, ingressos, lista de espera |
| P2 | Página da série | Edições da série e passes |
| P3 | Seleção de ingressos | Tipos, lotes, caravana, upsell, cupom |
| P4 | Mapa de assentos | Escolha do lugar (Premium) |
| P5 | Checkout: dados | Dados do comprador e dos participantes, formulário, consentimentos |
| P6 | Checkout: pagamento | Total por forma de pagamento; Pix, boleto, cartão, Pix recorrente |
| P7 | Pix / boleto aguardando | QR/código, contagem do prazo, confirmação automática |
| P8 | Confirmação | Resumo do pedido, ingressos, adicionar ao calendário |
| P9 | Checkout embutido (modal) | P3 a P8 dentro do site do produtor |
| P10 | Acesso à área do pedido | Login por link mágico no e-mail |
| P11 | Área do pedido | Ingressos e QR, parcelas do Pix recorrente, transferência, reembolso, recibo |
| P12 | Nomear integrantes da caravana | Líder preenche ou envia convites |
| P13 | Aceite de convite (caravana ou transferência) | Integrante preenche dados e recebe o ingresso |
| P14 | Lista de espera | Inscrição e oferta de vaga |
| P15 | Pesquisa NPS | Nota e comentário |
| P16 | Certificado | Download e validação pública por código |
| P17 | Preferências de e-mail | Descadastro e consentimentos (LGPD) |

### 10.2 Produtor (painel web)

| # | Tela | Função |
| --- | --- | --- |
| O1 | Cadastro e login | Conta do produtor |
| O2 | Onboarding | Dados PF/PJ, recebedor GeffinPay, importação opcional |
| O3 | Início | Resumo de vendas, próximos eventos, repasses, alertas |
| O4 | Lista de eventos | Rascunhos, publicados, encerrados; "criar próxima edição" |
| O5 | Editor do evento: dados e página | Informações, capa, programação, IA de texto |
| O6 | Editor: ingressos e lotes | Tipos, lotes, meia-entrada, caravana, passes, formulário |
| O7 | Editor de mapa de assentos | Setores e lugares (Premium) |
| O8 | Editor: vendas | Cupons, upsell, formas de pagamento, Pix recorrente, taxa repassada/absorvida |
| O9 | Simulador de custo | Comprador paga × produtor recebe por forma de pagamento |
| O10 | Checkout embutido e rastreamento | Script JS, botão, pixel Meta, GA4, gerador de UTM |
| O11 | Comunicação do evento | Lembretes, recuperação de carrinho, modelos de e-mail |
| O12 | Painel do evento | Vendas, lotes, origem, comparecimento ao vivo |
| O13 | Pedidos | Busca, detalhes, reembolso, reenvio de ingresso |
| O14 | Participantes | Lista, check-in, exportação |
| O15 | Cortesias e listas VIP | Emissão e controle |
| O16 | Lista de espera | Fila e ofertas enviadas |
| O17 | Promoters | Convites, comissões por tipo, ranking, vendas |
| O18 | Coprodutores (split) | Recebedores e percentuais |
| O19 | Financeiro | Saldo em trânsito, repasses, extrato, antecipação |
| O20 | Borderô do evento | Relatório consolidado exportável |
| O21 | CRM: contatos | Busca, filtros, tags, exportação |
| O22 | CRM: perfil do contato | Histórico, presença, score, NPS, origem |
| O23 | CRM: segmentos | Filtros salvos |
| O24 | CRM: importação CSV | Upload, mapeamento de colunas, edição de origem |
| O25 | CRM: campanhas | Criação, envio, resultados; IA de texto |
| O26 | Pré-venda para a base | Segmento, lote exclusivo, datas |
| O27 | NPS e relatório pós-evento | Resultados, comparecimento, origem das vendas |
| O28 | Certificados | Modelos por papel, emissão |
| O29 | CFP: configuração | Prazos, trilhas, formatos, formulário |
| O30 | CFP: propostas e avaliação | Lista, notas, decisão, avaliadores |
| O31 | Programação | Grade montada a partir das palestras aprovadas |
| O32 | Patrocinadores | Cotas, convites, métricas, relatórios |
| O33 | Séries | Edições e passes |
| O34 | Equipe | Usuários e papéis |
| O35 | Assistente de IA | Sugestão de preço e lote, resumos |
| O36 | White label | Domínio, cores, logo, remetente (Premium) |
| O37 | Plano e cobrança | Plano atual, upgrade, faturas do Premium |
| O38 | Loja: catálogo | Seleção do evento, categorias, busca, preço final por faixa, badge de prazo em cada produto, ordenação por prazo mais próximo |
| O39 | Loja: produto | Fotos, variações, quantidade, gabarito, upload da arte, badge de prazo com a data-limite |
| O40 | Gerador de crachás | Modelo, campos, prévia com participantes reais, data de corte |
| O41 | Loja: carrinho e pagamento | Endereço, frete por fornecedor, badge de prazo por item, checkout ou saldo de vendas |
| O42 | Pedidos da loja | Status, aprovação da prova, rastreio, confirmação de recebimento, reclamação, notas fiscais |
| O43 | Upsell sob demanda | Produto do catálogo, preço ao participante, variações, data de corte, pedido consolidado |

### 10.3 Equipe (PWA)

| # | Tela | Função |
| --- | --- | --- |
| E1 | Login e seleção do evento | Acesso pelo papel; download da lista para uso offline |
| E2 | Leitor de QR | Validação com status (ok, já usado, pendente, inválido) |
| E3 | Busca manual | Check-in por nome ou CPF |
| E4 | Venda na porta | Seleção de ingresso, Pix na tela ou link de cartão |
| E5 | Sincronização | Status offline/online e pendências |

### 10.4 Promoter (web)

| # | Tela | Função |
| --- | --- | --- |
| R1 | Aceite do convite | Termos e cadastro de recebedor no GeffinPay |
| R2 | Painel do promoter | Link, cupom, vendas, comissão, ranking, extrato por evento |

### 10.5 Palestrante e avaliador (web)

| # | Tela | Função |
| --- | --- | --- |
| S1 | Página de submissão do CFP | Regras, trilhas, formulário |
| S2 | Minhas propostas | Status, edição até o prazo, confirmação e envio de materiais |
| S3 | Avaliação | Tela do avaliador com propostas e critérios |

### 10.6 Patrocinador (web + PWA)

| # | Tela | Função |
| --- | --- | --- |
| T1 | Aceite do convite e edição da página | Logo, textos, links, materiais |
| T2 | Painel do patrocinador | Visitas, cliques, cupons, leads, relatório |
| T3 | Leitor de leads (PWA) | Scan do QR no estande (Premium) |

### 10.7 Fornecedor (web)

| # | Tela | Função |
| --- | --- | --- |
| F1 | Aceite do convite | Termos e cadastro de recebedor no GeffinPay |
| F2 | Fila de pedidos | Pedidos novos, aguardando prova, em produção, enviados |
| F3 | Detalhe do pedido | Download da arte, envio da prova, mudança de status, código de rastreio |
| F4 | Extrato | Saldo com saque bloqueado por pedido (aguardando rastreio), saldo liberado, saques e compensações |
| F5 | Catálogo (fase 2) | Produtos, variações, custo por faixa, prazos; status de aprovação; markup e preço final só para leitura |
| F6 | Tabela de frete (fase 2) | Valor e prazo por faixa de CEP ou região |

### 10.8 Backoffice interno

| # | Tela | Função |
| --- | --- | --- |
| B1 | Produtores | Busca, plano, status de KYC, bloqueio |
| B2 | Eventos | Moderação e suporte |
| B3 | Financeiro | Saldos, repasses, antecipações, reserva, conciliação com GeffinPay |
| B4 | Reembolsos e chargebacks | Disputas e débitos em saldo |
| B5 | Planos e preços | Configuração de taxas, limites e Enterprise |
| B6 | Uso e custos | E-mails, IA, armazenamento por conta |
| B7 | Fornecedores | Cadastro, convite, status do recebedor, prazos de atendimento |
| B8 | Produtos e markup | Cadastro de produtos (fase 1), fila de aprovação de produtos novos (fase 2), markup por produto e padrão por categoria |
| B9 | Pedidos da loja e disputas | Acompanhamento, atrasos, mediação de reclamações |

## 11. Comparativo com os concorrentes

### 11.1 Quanto a plataforma fica por ingresso

Taxa pública da plataforma, 1 ingresso por pedido (mesmo critério da análise competitiva). A nossa já inclui o processamento.

| Plataforma | Ingresso de R$ 10 | Ingresso de R$ 30 | Ingresso de R$ 100 |
| --- | --- | --- | --- |
| **Nossa — Pro** | R$ 2,99 (29,9%), processamento incluso | R$ 2,99 (10%), processamento incluso | **R$ 6,90 (6,9%)**, processamento incluso |
| **Nossa — Pro, 4 ingressos no mesmo pedido (por ingresso)** | **R$ 0,75 (7,5%)** | **R$ 2,07 (6,9%)** | **R$ 6,90 (6,9%)** |
| **Nossa — Premium** | R$ 2,99 (29,9%) + mensalidade | R$ 2,99 (10%) + mensalidade | **R$ 5,90 (5,9%)** + mensalidade |
| Sympla | R$ 3,99 (39,9%) + processamento | R$ 3,99 (13,3%) + processamento; comprador paga R$ 34,84 se repassada | R$ 10,00 (10%) + processamento; comprador paga R$ 112,75 se repassada |
| Doity | R$ 1,00 (10%) | R$ 3,00 (10%) | R$ 10,00 (10%) |
| e-Inscrição | R$ 1,90 (19%) | R$ 2,37 (7,9%) | R$ 7,90 (7,9%) |
| Eventiza | R$ 2,50 (25%) | R$ 2,55 (8,5%) | R$ 8,50 (8,5%) |
| 4.events | a partir de R$ 0,45 | a partir de R$ 1,35 | a partir de R$ 4,50 |

### 11.2 Quanto o comprador paga no total (1 ingresso, taxa repassada)

Nossa taxa é igual em Pix, boleto e cartão até 6x. Para Doity, e-Inscrição e Eventiza a análise indica processamento incluso ou não detalhado; usamos a taxa pública como total.

| Plataforma | R$ 10 | R$ 30 | R$ 100 |
| --- | --- | --- | --- |
| **Nossa — Pro** | R$ 12,99 | R$ 32,99 | **R$ 106,90** |
| **Nossa — Pro, 4 ingressos no mesmo pedido (por ingresso)** | **R$ 10,75** | **R$ 32,07** | **R$ 106,90** |
| **Nossa — Premium** | R$ 12,99 | R$ 32,99 | **R$ 105,90** |
| Sympla | ~R$ 14,30 | R$ 34,84 | R$ 112,75 |
| Doity | R$ 11,00 | R$ 33,00 | R$ 110,00 |
| e-Inscrição | R$ 11,90 | R$ 32,37 | R$ 107,90 |
| Eventiza | R$ 12,50 | R$ 32,55 | R$ 108,50 |
| 4.events | não público | não público | não público |

Leitura honesta: com 1 ingresso por pedido, somos os mais baratos entre as taxas públicas a partir de ~R$ 38 (Doity a partir de R$ 29,90, Eventiza de R$ 35,18, e-Inscrição de R$ 37,85) e em qualquer faixa quando o pedido tem vários ingressos. Perdemos no ingresso barato avulso por causa do mínimo de R$ 2,99, que existe porque o Pix custa R$ 2,49. A redução depende de volume (seção 6.4). A 4.events só divulga "a partir de", em venda consultiva.

### 11.3 Recursos e condições

| | **Nossa** | Sympla | Doity | e-Inscrição | Eventiza | 4.events |
| --- | --- | --- | --- | --- | --- | --- |
| Mensalidade | Não (Pro); R$ 397 (Premium) | Não | Não | Não | Não | Light não; Completa sim |
| Evento gratuito | Grátis | Grátis | Grátis (até 500) | Grátis | Grátis | Light grátis |
| Taxa sobre venda | 6,9% / 5,9%, processamento incluso | 10% + 2–2,5% | 10% | 7,9% | 8,5% | A partir de 4,5% |
| Mínimo por ingresso | R$ 2,99 **por pedido** (não por ingresso) | R$ 3,99 | Inscrição mín. R$ 10 | R$ 1,90 | R$ 2,50 | Não público |
| Prazo de repasse | D+7 da compra, automático | Até 3 dias úteis após o evento | Pix/boleto na hora; cartão 14 dias | Não público | Não público | "Repasse rápido" |
| Antecipação | D+1 por 1,99% / 1,49% | 3,49% | Não identificada | Sob avaliação | Taxa não pública | Não pública |
| Tarifa de repasse | Não | R$ 7,50 fora de 4 bancos | Não identificada | Não | Não identificada | Não identificada |
| Parcelamento | Cartão 2x–6x sem acréscimo; Pix recorrente (+R$ 2,49 por parcela extra) | Cartão 12x | Cartão 12x | Cartão 12x; boleto 12x | Cartão 12x | Depende do gateway |
| Marketplace | Não (decisão) | Sim | Não | Vitrine | Sim | Não |
| CRM entre edições | Sim, com score e pré-venda | Não identificado | Não identificado | Não identificado | Não identificado | Sim (Completa) |
| Anti no-show | Lembretes, score, transferência, lista de espera | Não identificado | Não identificado | E-mails pré-evento | Lista de espera | Não identificado |
| Promoters com comissão paga via split | Sim | Cupom + kit | Não | Não | Painel sem pagamento | Revendedores, sem pagamento identificado |
| Split entre sócios | Sim | Não identificado | Não identificado | Não identificado | Não identificado | Não identificado |
| Caravana/grupo com desconto | Sim | Não identificado | Não identificado | Desconto por combo | Pacotes e combos | Caravanas |
| Checkout embutido | Sim | Widget | Não identificado | Não identificado | Widget | Não identificado |
| CFP integrado | Sim, todos os planos | Não | Curadoria (sob consulta) | Não | Não | Recrutamento de palestrantes |
| Painel do patrocinador | Sim; leads no Premium | Não | CAEX (sob consulta) | Não | Não | Sim (Completa) |
| White label | Premium, preço público | Não identificado | Não identificado | Não identificado | Não identificado | Completa, sob proposta |
| App do comprador | Não (web) | Sim | Sim (pago) | Não identificado | Sim | White label |
| API/integrações | Não (decisão) | API, Zapier, Pluga | API só leitura | Pluga, Zapier | Webhooks | API aberta |
| Loja de papelaria e personalizados para o produtor | Sim, com crachás nominais e upsell sob demanda | Marketplace de fornecedores de serviços (Conecta), sem pedido integrado | Não identificado | Não identificado | Não identificado | Não identificado |
| IA | Textos, preço e lote, resumo de NPS | Só gerador de prompt externo | Não identificada | Não identificada | Validação de e-mail | Site, matchmaking |

## 12. Premissas a validar com o GeffinPay e riscos

| Premissa ou risco | Por que importa | Ação |
| --- | --- | --- |
| Liquidação do cartão permite repasse em D+7 | Se o GeffinPay liquidar o cartão em D+30 ou por parcela, a plataforma financia a diferença | Confirmar prazo de liquidação e custo de antecipação na ponta do GeffinPay |
| Split com recebedores externos (promoters, coprodutores) | Base da comissão automática e do split | Confirmar limite de recebedores por transação, KYC exigido e custo por recebedor |
| Pix recorrente cobrado por parcela | Modelo assume R$ 2,49 por parcela, repassado ao comprador | Confirmar tarifa por parcela e regras de falha de cobrança |
| Devolução do custo do gateway em reembolso | Define quem absorve o processamento de pedidos reembolsados | Confirmar se o GeffinPay devolve a tarifa em estornos |
| Taxas atuais do GeffinPay (regra) | Obrigam o mínimo de R$ 2,99 por pedido; perdemos no ingresso barato avulso | Crescer nos segmentos onde já ganhamos e renegociar ao atingir a meta de volume (seção 6.4) |
| Parcelamento só até 6x | Concorrentes oferecem 12x | Posicionar Pix recorrente para quem precisa de mais parcelas; perguntar sobre 7x–12x |
| Sem marketplace | Produtor sem audiência não encontra demanda aqui | Foco em produtores com público próprio e eventos recorrentes |
| Sem WhatsApp | Canal de maior abertura no Brasil; lembretes só por e-mail | Medir abertura dos lembretes; reavaliar depois |
| Sem API | Produtores maiores podem exigir integração com CRM/ERP | Exportações em CSV; reavaliar para Enterprise |
| Margem fina em pedidos de R$ 40–55 no cartão parcelado | Pior caso R$ 0,42 (Pro) e R$ 0,09 (Premium) por pedido | Acompanhar mix de meios de pagamento; mensalidade cobre o Premium |
| Leis de taxa de conveniência por estado | Configuração automática ficou fora do escopo | Aviso no termo de uso e opção de absorver a taxa |
| Nota fiscal da intermediação (decidido: plataforma só intermedeia) | Fornecedor emite a nota do produto e do frete ao produtor; plataforma emite nota de serviço da comissão | Validar com contador o código de serviço (ISS) e o texto dos termos que caracterizam a intermediação |
| Saque bloqueado do fornecedor até o rastreio | O split é no pagamento; a proteção do produtor depende do bloqueio de saque | Confirmar no GeffinPay o bloqueio por pedido, o estorno com saque bloqueado e quem paga a tarifa no split |
| Custo da transferência interna (pagamento com saldo) | Transferência é possível; custo desconhecido pode reduzir a margem do markup | Confirmar o custo com o GeffinPay; se houver, cobrir pelo markup como no checkout |
| Atraso ou qualidade do fornecedor | Item chega depois do evento, sem tempo para entregar no check-in, ou fora da prova | Prazos negociados em contrato, data-limite de compra no catálogo, margem de segurança, mediação e compensação |

## 13. Fora do escopo

App do comprador, marketplace de descoberta, API pública, webhooks e integrações (Zapier, Pluga, RD, ERPs), WhatsApp, caução em evento gratuito, reconfirmação de presença, configuração automática de taxa por estado, proteção de pedido, venda de cotas de patrocínio pela plataforma, taxa sobre comissões, tarifa por repasse, reconhecimento facial, PDV com maquininha física, módulos de expositores e trabalhos científicos. Na loja do produtor: integração com transportadoras (frete só por tabela) e venda de itens do catálogo direto ao participante fora do checkout do ingresso.
