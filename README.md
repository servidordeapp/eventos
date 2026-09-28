# Plataforma de eventos e ingressos

Estudo de negócio (sem código de produto ainda) para uma plataforma self-service de venda de ingressos e inscrições no Brasil.

**Tese:** vender ingresso virou commodity. O que falta no mercado é relacionamento com o público entre edições, dinheiro rápido e transparente e comissões pagas sozinhas. A plataforma trata cada evento como **uma edição de um relacionamento contínuo**: o produtor termina o evento com uma base viva (CRM com histórico de compra e presença), vende a próxima edição primeiro para quem já foi, paga promoters e sócios via split e recebe em D+7 sem precisar pedir.

## Em resumo

| | |
| --- | --- |
| **Público** | Eventos anuais e recorrentes, comunidades e meetups, festas e shows médios, coproduções, grupos/excursões, produtores com site próprio |
| **Gateway** | GeffinPay, exclusivo (Pix, boleto, cartão à vista e 2x–6x, Pix recorrente, split) |
| **Repasse** | D+7 da compra (fim do prazo de arrependimento do CDC); antecipação para D+1 paga |
| **Diferenciais** | CRM pós-evento, pré-venda para a base, promoters e coprodutores pagos via split, taxa única e pública, mínimo por pedido (não por ingresso), checkout embutido, score de presença contra no-show |
| **Fora do escopo** | App do comprador, marketplace de descoberta, API/webhooks/integrações, WhatsApp |

## Planos

| | Grátis | Pro | Premium | Enterprise |
| --- | --- | --- | --- | --- |
| Para quem | Eventos gratuitos | Qualquer evento pago | Volume ou marca própria (white label) | Grandes volumes |
| Mensalidade | R$ 0 | R$ 0 | R$ 397/mês (anual) ou R$ 497 (mensal) | Sob consulta |
| Taxa | — | 6,9% do pedido, mín. R$ 2,99 por pedido | 5,9%, mín. R$ 2,99 por pedido | Negociada |
| Antecipação D+1 | — | 1,99% | 1,49% | Negociada |

Processamento do gateway incluso na taxa; preço igual para o comprador em Pix, boleto e cartão até 6x.

## Fontes de receita

1. **Taxa Pro** — principal.
2. **Assinatura Premium** — recorrente e previsível.
3. **Antecipação** — complementar, margem alta.
4. **Enterprise** — contratos pontuais.
5. **Loja do produtor** — papelaria, brindes e personalizados de fornecedores cadastrados; a plataforma só intermedeia e cobra markup. Única receita que também vem de eventos gratuitos.

## Documentos

| Arquivo | Conteúdo |
| --- | --- |
| [Análise competitiva](<Análise competitiva — plataformas de eventos e ingressos (BR).md>) | Sympla, Ingresso.com, Uhuu, Doity, e-Inscrição, BlueTicket, Eventiza e 4.events: taxas, funcionalidades, pontos fracos e oportunidades |
| [Modelo de negócios](<Modelo de negócios — plataforma de eventos e ingressos.md>) | Decisões tomadas, público, planos e preços, custos do gateway, módulos e regras de negócio, fluxos, telas, riscos |
| [Simulações financeiras](<Simulações financeiras — plataforma de eventos e ingressos.md>) | Cenários de volume, unit economics, sensibilidade, metas de faturamento e métricas a acompanhar (gerado pelo script abaixo) |
| `simulacao_financeira.py` + `simulacao_template.md` | Script que calcula as tabelas das simulações a partir das premissas |

Ordem de leitura sugerida: análise competitiva → modelo de negócios → simulações.

## Regerar as simulações

Premissas ficam em `P` e `PERFIS` no topo de `simulacao_financeira.py`. Valores marcados como "modelo" são decisões de preço; o resto é premissa editável.

```sh
python3 simulacao_financeira.py          # regera o .md de simulações a partir do template
python3 simulacao_financeira.py --debug  # só imprime as tabelas
```

Sem dependências além do Python 3. O script confere a própria conta contra as tabelas do modelo de negócios antes de gerar o documento.

## Status

Fase de estudo. Premissas críticas a validar antes de confiar nas projeções: mix real de meios de pagamento, ingressos por pedido, prazo de liquidação do cartão no GeffinPay, retenção (2ª edição na plataforma) e CAC por perfil. Detalhes na seção 12 do modelo de negócios e na seção 16 das simulações.
