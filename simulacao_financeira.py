"""Simulações financeiras da plataforma de eventos.

Uso: python3 simulacao_financeira.py            (gera o .md a partir de simulacao_template.md)
     python3 simulacao_financeira.py --debug    (só imprime as tabelas)

Tudo que está em P e PERFIS é PREMISSA editável, exceto o que vem marcado como
"modelo" (preço definido no documento de modelo de negócios). Altere e rode de novo.
"""
from copy import deepcopy
from pathlib import Path
import re

# ---------------------------------------------------------------- PREMISSAS
P = {
    # modelo (seções 5, 6 e 8.14 do modelo de negócios) — não alterar sem decisão de preço
    "taxa_pro": 0.069,         # modelo: taxa única 6,9% do pedido, processamento incluso
    "taxa_premium": 0.059,     # modelo: taxa única 5,9% do pedido
    "min_pedido": 2.99,        # modelo: mínimo R$ 2,99 por pedido (Pro e Premium)
    "mens_premium": 397.0,     # modelo: R$ 397/mês no plano anual
    "mens_premium_mensal": 497.0,  # modelo: R$ 497 no plano mensal
    "antecip_pro": 0.0199,     # modelo: antecipação D+1, Pro
    "antecip_prem": 0.0149,    # modelo: antecipação D+1, Premium
    "gw_pix": 2.49,            # modelo: GeffinPay Pix/boleto, fixo por transação
    "gw_card_fixo": 0.49,      # modelo: GeffinPay cartão, fixo
    "gw_card": 0.0399,         # modelo: cartão à vista, % do total
    "gw_parc": 0.0449,         # modelo: cartão 2x–6x, % do total
    # PREMISSAS (não constam do modelo)
    "mix_pix": 0.50, "mix_cartao": 0.35, "mix_parcelado": 0.15,  # boleto somado ao Pix (mesmo custo)
    "reembolso": 0.03,         # % dos pedidos reembolsados até D+7 (taxa devolvida; gateway fica com o produtor)
    "pct_antecipado": 0.10,    # % do GMV que os produtores antecipam
    "funding": 0.002,          # custo de funding da antecipação (~1%/mês x 6 dias)
    "tributos": 0.0865,        # PIS 0,65% + COFINS 3% + ISS 5% (lucro presumido) sobre a receita bruta
    "custo_inscrito": 0.05,    # e-mails, armazenamento, QR, por inscrito
    "custo_evento_pro": 10.0,  # suporte/IA por evento (Grátis/Pro)
    "custo_evento_prem": 250.0,  # plantão no dia + IA ilimitada, por evento Premium
    "chargeback": 0.0005,      # perda de chargeback não recuperada do produtor, % GMV
    "pct_cartao_d30": 0.50,    # parte do GMV em cartão (capital de giro se GeffinPay liquidar D+30)
    # loja de papelaria e personalizados
    "markup": 0.30,            # markup médio (modelo sugere 20–40%, piso 12%)
    "frete": 0.06,             # frete sem markup, % do custo do fornecedor (exemplos do modelo: 3–8%)
    "loja_op": 15.0,           # mediação/suporte por pedido da loja
    "loja": True,
    "min_ingresso": None,      # usado só para recalcular a versão anterior (mínimo por ingresso)
}

# preço da versão anterior (27/set, 15h): 4,9%/2,9%, mín. R$ 0,99 por ingresso, processamento
# repassado ao comprador (custo zero para a plataforma), Premium R$ 497, sem loja
P_ANTIGO = dict(P, taxa_pro=0.049, taxa_premium=0.029, min_ingresso=0.99, mens_premium=497.0,
                mens_premium_mensal=597.0, gw_pix=0, gw_card_fixo=0, gw_card=0, gw_parc=0, loja=False)

# eventos/ano, inscritos/evento, % pagantes, ticket médio pago, ingressos por pedido (ipp),
# % dos eventos que compram na loja e custo médio do fornecedor por compra
PERFIS = {
    "A": dict(nome="Pequeno organizador", eventos=3, inscritos=150, pct_pago=0.80, ticket=40, ipp=1.5,
              loja_pct=0.10, loja_gasto=400),
    "B": dict(nome="Organizador médio", eventos=6, inscritos=600, pct_pago=0.85, ticket=80, ipp=1.5,
              loja_pct=0.25, loja_gasto=1500),
    "C": dict(nome="Grande produtor", eventos=10, inscritos=5000, pct_pago=0.95, ticket=150, ipp=1.8,
              loja_pct=0.20, loja_gasto=5000),
    "D": dict(nome="Corporativo / congresso", eventos=4, inscritos=800, pct_pago=0.85, ticket=450, ipp=1.1,
              loja_pct=0.60, loja_gasto=8000),
    "E": dict(nome="Comunidade / meetup", eventos=12, inscritos=80, pct_pago=0.30, ticket=25, ipp=1.2,
              loja_pct=0.10, loja_gasto=300),
    "F": dict(nome="Festas e casas com promoters", eventos=12, inscritos=1000, pct_pago=1.00, ticket=60, ipp=2.0,
              loja_pct=0.15, loja_gasto=1500),
}

CENARIOS = {  # quantidade de clientes por perfil
    "1. Conservador": dict(A=20, B=3, C=0, D=1, E=10, F=1),
    "2. Inicial": dict(A=50, B=10, C=1, D=2, E=30, F=3),
    "3. Base": dict(A=150, B=40, C=4, D=8, E=80, F=10),
    "4. Crescimento": dict(A=500, B=120, C=12, D=25, E=250, F=30),
    "5. Escala": dict(A=2000, B=400, C=40, D=80, E=1000, F=100),
}

CARTEIRAS = {
    "Exemplo (100/30/10/5)": dict(A=100, B=30, C=10, D=5),
    "A. Primeiros clientes": dict(A=30, B=5, D=1, E=15, F=1),
    "B. Product-market fit": dict(A=300, B=60, C=5, D=10, E=150, F=20),
    "C. Escala": dict(A=3000, B=600, C=60, D=120, E=1500, F=150),
}

METAS = [("R$ 10 mil/mês", 10e3), ("R$ 50 mil/mês", 50e3), ("R$ 100 mil/mês", 100e3),
         ("R$ 500 mil/mês", 500e3), ("R$ 1 milhão/mês", 1e6), ("R$ 10 milhões/ano", 10e6 / 12)]

# ---------------------------------------------------------------- CÁLCULO
KEYS = ["eventos", "inscritos", "pagos", "pedidos", "gmv", "taxa", "gateway", "mensalidade", "antecip",
        "loja_gmv", "loja", "loja_custo", "bruta", "trib", "liq", "cv", "margem", "desconto_premium", "premium"]


def fee(v, taxa, p=P, ipp=1):
    """Taxa única por pedido = max(valor do pedido x taxa ; R$ 2,99)."""
    return max(v * taxa, p["min_ingresso"] * ipp if p["min_ingresso"] else p["min_pedido"])


def gw(total, p=P, meio=None):
    """Custo GeffinPay de um pedido cujo total cobrado é `total` (mix de meios se meio=None)."""
    c = {"pix": p["gw_pix"], "cartao": p["gw_card_fixo"] + p["gw_card"] * total,
         "parcelado": p["gw_card_fixo"] + p["gw_parc"] * total}
    if meio:
        return c[meio]
    return sum(p["mix_" + m] * c[m] for m in c)


def cliente(pf, p=P, plano=None):
    """Métricas anuais de 1 cliente. Premium escolhido se sair mais barato para ele."""
    ev, t, ipp = pf["eventos"], pf["ticket"], pf["ipp"]
    inscritos = ev * pf["inscritos"]
    pagos = inscritos * pf["pct_pago"]
    pedidos = pagos / ipp
    v = ipp * t
    gmv = pagos * t
    f_pro, f_prem = fee(v, p["taxa_pro"], p, ipp), fee(v, p["taxa_premium"], p, ipp)
    mens = 12 * p["mens_premium"]
    premium = plano == "premium" if plano else pedidos * f_prem + mens < pedidos * f_pro
    f = f_prem if premium else f_pro
    ok = 1 - p["reembolso"]
    taxa = pedidos * f * ok
    gateway = pedidos * gw(v + f, p) * ok  # taxa repassada: gateway incide sobre pedido + taxa
    mensal = mens if premium else 0.0
    antecipado = gmv * p["pct_antecipado"]
    antecip = antecipado * (p["antecip_prem"] if premium else p["antecip_pro"])
    # loja: plataforma fica com o markup e paga o gateway do pedido ao fornecedor
    compras = ev * pf.get("loja_pct", 0) * p["loja"]
    custo_f = compras * pf.get("loja_gasto", 0)
    loja_total = custo_f * (1 + p["markup"] + p["frete"])
    loja = custo_f * p["markup"]
    loja_custo = (compras * gw(loja_total / compras, p) if compras else 0) + compras * p["loja_op"]
    bruta = taxa + mensal + antecip + loja
    trib = bruta * p["tributos"]
    cv = (gateway + loja_custo + inscritos * p["custo_inscrito"]
          + ev * (p["custo_evento_prem"] if premium else p["custo_evento_pro"])
          + gmv * p["chargeback"] + antecipado * p["funding"])
    return dict(eventos=ev, inscritos=inscritos, pagos=pagos, pedidos=pedidos, gmv=gmv, taxa=taxa,
                gateway=gateway, mensalidade=mensal, antecip=antecip, loja_gmv=loja_total, loja=loja,
                loja_custo=loja_custo, bruta=bruta, trib=trib, liq=bruta - trib, cv=cv,
                margem=bruta - trib - cv, premium=1 if premium else 0,
                desconto_premium=pedidos * (f_pro - f_prem) * ok - mens if premium else 0.0)


def carteira(counts, p=P, perfis=PERFIS):
    tot = dict.fromkeys(KEYS, 0.0)
    por = {}
    for k, n in counts.items():
        c = cliente(perfis[k], p)
        por[k] = {m: v * n for m, v in c.items()}
        por[k]["n"] = n
        for m in KEYS:
            tot[m] += c[m] * n
    tot["clientes"] = sum(counts.values())
    tot["por"] = por
    return tot


def liq_gw(r):
    """Receita de ingressos líquida do gateway (taxa − processamento), comparável à versão anterior."""
    return r["taxa"] - r["gateway"]


# ---------------------------------------------------------------- FORMATAÇÃO BR
def num(v, d=0):
    s = f"{v:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v, d=0):
    if abs(v) >= 1e6:
        return ("−" if v < 0 else "") + f"R$ {num(abs(v) / 1e6, 2)} mi"
    return ("−" if v < 0 else "") + f"R$ {num(abs(v), d)}"


def pct(v, d=1):
    return f"{num(v * 100, d)}%"


def dpct(v):
    return ("+" if v > 0 else "") + pct(v)


def tabela(head, rows, align=None):
    align = align or ["---"] + ["---:"] * (len(head) - 1)
    out = ["| " + " | ".join(head) + " |", "| " + " | ".join(align) + " |"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def b(s):
    return f"**{s}**"


# ---------------------------------------------------------------- TABELAS
T = {}  # placeholders {{nome}} do template
p = P

# seção 2: economia por pedido
PEDIDOS = [(1, 10), (4, 10), (1, 30), (2, 30), (1, 43.33), (1, 60), (1, 100), (1, 300), (1, 1000)]
rows = []
for n, t in PEDIDOS:
    v = n * t
    fp, fr = fee(v, p["taxa_pro"]), fee(v, p["taxa_premium"])
    m = {k: fp - gw(v + fp, meio=k) for k in ("pix", "cartao", "parcelado")}
    rows.append([f"{n} × {brl(t, 2)}", brl(fp, 2), pct(fp / v), brl(m["pix"], 2), brl(m["cartao"], 2),
                 brl(m["parcelado"], 2), b(brl(fp - gw(v + fp), 2)), b(pct((fp - gw(v + fp)) / v, 2)),
                 brl(fr, 2), brl(fr - gw(v + fr), 2), brl(max(t * 0.049, 0.99) * n, 2)])
T["t_pedido"] = tabela(["Pedido", "Taxa Pro", "Taxa % do pedido", "Margem Pix", "Margem cartão",
                        "Margem 2x–6x", "Margem no mix", "Margem % do pedido", "Taxa Premium",
                        "Margem Premium no mix", "Versão anterior: receita líquida (4,9%, mín. R$ 0,99/ingresso)"], rows)
T["min_pro"] = brl(p["min_pedido"] / p["taxa_pro"], 2)
T["min_prem"] = brl(p["min_pedido"] / p["taxa_premium"], 2)
T["prem_be_anual"] = brl(p["mens_premium"] / (p["taxa_pro"] - p["taxa_premium"]))
T["prem_be_mensal"] = brl(p["mens_premium_mensal"] / (p["taxa_pro"] - p["taxa_premium"]))
T["prem_be_ano"] = brl(12 * p["mens_premium"] / (p["taxa_pro"] - p["taxa_premium"]))
T["gw_pct_100"] = pct(gw(106.90) / 100, 2)
T["mix"] = f"Pix/boleto {pct(p['mix_pix'], 0)}, cartão à vista {pct(p['mix_cartao'], 0)}, 2x–6x {pct(p['mix_parcelado'], 0)}"

# seção 3: perfis
rows = []
for k, pf in PERFIS.items():
    c = cliente(pf)
    rows.append([f"{k} — {pf['nome']}", pf["eventos"], num(pf["inscritos"]), pct(pf["pct_pago"], 0),
                 brl(pf["ticket"]), num(pf["ipp"], 1), brl(c["gmv"]), "Premium" if c["premium"] else "Pro",
                 brl(c["taxa"] + c["mensalidade"] + c["antecip"]), brl(c["gateway"]), brl(c["loja"]),
                 brl(c["bruta"]), pct(liq_gw(c) / c["gmv"], 2), brl(c["margem"]), brl(c["margem"] / pf["eventos"])])
T["t_perfis"] = tabela(["Perfil", "Eventos/ano", "Inscritos/evento", "% pagos", "Ticket", "Ingressos/pedido",
                        "GMV/ano", "Plano", "Receita ingressos/ano", "Custo gateway/ano", "Receita loja/ano",
                        "Receita bruta/ano", "Take rate líquido do gateway", "Margem contrib./ano",
                        "Margem/evento"], rows, ["---"] + ["---:"] * 6 + [":---:"] + ["---:"] * 7)
T["t_perfis_loja"] = tabela(["Perfil", "% dos eventos que compram", "Custo médio do fornecedor por compra",
                             "Markup", "Compras/ano", "Receita loja/ano", "Custo (gateway + mediação)/ano",
                             "Margem loja/ano (antes de tributos)"],
                            [[f"{k}", pct(pf["loja_pct"], 0), brl(pf["loja_gasto"]), pct(p["markup"], 0),
                              num(pf["eventos"] * pf["loja_pct"], 1), brl(cliente(pf)["loja"]),
                              brl(cliente(pf)["loja_custo"]), brl(cliente(pf)["loja"] - cliente(pf)["loja_custo"])]
                             for k, pf in PERFIS.items()])

rows = []
for k, pf in PERFIS.items():
    pro, prem = cliente(pf, plano="pro"), cliente(pf, plano="premium")
    rows.append([k, brl(pro["bruta"]), brl(prem["bruta"]), brl(pro["margem"]), brl(prem["margem"]),
                 brl(pro["margem"] - prem["margem"]), "Premium" if cliente(pf)["premium"] else "Pro"])
T["t_perfis_plano"] = tabela(["Perfil", "Receita bruta se Pro", "Receita bruta se Premium", "Margem se Pro",
                              "Margem se Premium", "Diferença de margem (Pro − Premium)",
                              "Plano racional p/ o cliente"], rows)


def resumo_cenarios(cens, mensal=False):
    rows = []
    div = 12 if mensal else 1
    for nome, cnt in cens.items():
        r = carteira(cnt)
        rows.append([nome, num(r["clientes"]), num(r["eventos"] / div), num(r["inscritos"] / div),
                     num(r["pagos"] / div), brl(r["gmv"] / r["pagos"]), brl(r["gmv"] / div),
                     brl((r["taxa"] + r["mensalidade"] + r["antecip"]) / div), brl(r["loja"] / div),
                     brl(r["bruta"] / div), brl(r["trib"] / div), brl(r["liq"] / div), brl(r["gateway"] / div),
                     brl((r["cv"] - r["gateway"]) / div), brl(r["margem"] / div), pct(r["margem"] / r["bruta"], 0)])
    return tabela(["Cenário", "Clientes", "Eventos", "Inscritos", "Ingressos pagos", "Ticket médio", "GMV",
                   "Receita ingressos", "Receita loja", "Receita bruta", "Tributos", "Receita líquida",
                   "Custo gateway", "Outros custos variáveis", "Margem contrib.", "MC %"], rows)


T["t_cenarios_mix"] = tabela(["Cenário"] + list(PERFIS) + ["Total"],
                             [[n] + [num(c.get(k, 0)) for k in PERFIS] + [num(sum(c.values()))]
                              for n, c in CENARIOS.items()])
T["t_cenarios_ano"] = resumo_cenarios(CENARIOS)
T["t_cenarios_mes"] = resumo_cenarios(CENARIOS, mensal=True)

# seção 5: por ingressos pagos (ticket 80, 1,5 ingresso/pedido)
TK, IPP = 80, 1.5
rows = []
for n in [100, 500, 1_000, 5_000, 10_000, 50_000, 100_000, 500_000, 1_000_000]:
    ped, v = n / IPP, IPP * TK
    fp, fr = fee(v, p["taxa_pro"]), fee(v, p["taxa_premium"])
    rows.append([num(n), brl(TK), brl(n * TK), brl(ped * fp), brl(ped * gw(v + fp)), brl(ped * (fp - gw(v + fp))),
                 brl(ped * (fr - gw(v + fr)) + p["mens_premium"]),
                 brl(ped * (fp * (1 - p["reembolso"]) * (1 - p["tributos"]) - gw(v + fp) * (1 - p["reembolso"])))])
T["t_inscritos"] = tabela(["Ingressos pagos", "Ticket médio", "Volume (GMV)", "Taxa Pro cobrada (6,9%)",
                           "Custo gateway", "Pro líquido do gateway",
                           "Premium líquido do gateway (+ R$ 397, 1 cliente/mês)",
                           "Pro após reembolsos, tributos e gateway"], rows)

# seção 6: matriz ticket x volume
TICKETS = [10, 20, 50, 100, 200, 500, 1000]
VOLS = [100, 500, 1_000, 5_000, 10_000, 50_000, 100_000]


def por_ingresso(t, liquido):
    v = IPP * t
    f = fee(v, p["taxa_pro"])
    return (f - gw(v + f) if liquido else f) / IPP


T["t_matriz"] = tabela(["Ingressos pagos"] + [f"Ticket {brl(t)}" for t in TICKETS],
                       [[num(n)] + [brl(n * por_ingresso(t, False)) for t in TICKETS] for n in VOLS]
                       + [[b("Receita por ingresso")] + [b(brl(por_ingresso(t, False), 2)) for t in TICKETS]]
                       + [[b("Take rate cobrado")] + [b(pct(por_ingresso(t, False) / t, 2)) for t in TICKETS]])
T["t_matriz_liq"] = tabela(["Ingressos pagos"] + [f"Ticket {brl(t)}" for t in TICKETS],
                           [[num(n)] + [brl(n * por_ingresso(t, True)) for t in TICKETS] for n in VOLS]
                           + [[b("Margem por ingresso")] + [b(brl(por_ingresso(t, True), 2)) for t in TICKETS]]
                           + [[b("Take rate líquido")] + [b(pct(por_ingresso(t, True) / t, 2)) for t in TICKETS]]
                           + [["Versão anterior (4,9%, mín. R$ 0,99)"] + [pct(max(0.049 * t, 0.99) / t, 2) for t in TICKETS]])

# seção 7: eventos
EVENTOS = [("Meetup pago", 100, 20, 1.2), ("Workshop", 200, 100, 1.2), ("Conferência", 1_000, 150, 1.3),
           ("Congresso", 5_000, 300, 1.2), ("Grande evento", 20_000, 500, 2.0),
           ("Meetup a R$ 10 (avulso)", 100, 10, 1.0), ("Meetup a R$ 10 (grupos de 4)", 100, 10, 4.0)]
rows = []
for nome, n, t, ipp in EVENTOS:
    pf = dict(eventos=1, inscritos=n, pct_pago=1.0, ticket=t, ipp=ipp)
    pe = dict(p, mens_premium=p["mens_premium_mensal"] / 12)  # 1 mês de plano mensal
    for plano in ("pro", "premium"):
        c = cliente(pf, pe, plano)
        if plano == "premium" and not cliente(pf, pe)["premium"]:
            continue  # Premium só aparece quando sai mais barato para o produtor
        rows.append([f"{nome} ({num(n)} × {brl(t)}, {num(ipp, 1)}/pedido)", plano.capitalize(), brl(c["gmv"]),
                     brl(c["bruta"]), pct(c["bruta"] / c["gmv"], 2), brl(c["gateway"]), brl(c["trib"]),
                     brl(c["liq"]), brl(c["cv"] - c["gateway"]), brl(c["margem"]), pct(c["margem"] / c["gmv"], 2),
                     pct(c["margem"] / c["bruta"], 0)])
T["t_eventos"] = tabela(["Evento", "Plano", "GMV", "Receita bruta", "Taxa efetiva", "Custo gateway", "Tributos",
                         "Receita líquida", "Outros custos variáveis", "Margem contrib.", "Margem % do GMV", "MC %"],
                        rows, ["---", ":---:"] + ["---:"] * 10)

# seção 7.2: loja — exemplos do modelo (seção 8.14) e matriz adoção x markup
EX_LOJA = [("200 crachás a R$ 2,50", 500, 0.35, 40), ("500 canetas a R$ 1,80", 900, 0.30, 60),
           ("50 canecas a R$ 18", 900, 0.30, 50), ("100 camisetas a R$ 28", 2800, 0.25, 90)]
rows = []
for nome, custo, mk, fr in EX_LOJA:
    tot = custo * (1 + mk) + fr
    rev = custo * mk
    mg = rev - gw(tot)
    rows.append([nome, brl(custo), pct(mk, 0), brl(tot), brl(rev, 2), brl(rev - gw(tot, meio="pix"), 2),
                 brl(rev - gw(tot, meio="parcelado"), 2), brl(mg, 2),
                 brl(mg - rev * p["tributos"] - p["loja_op"], 2)])
T["t_loja_ex"] = tabela(["Pedido", "Custo fornecedor", "Markup", "Produtor paga (com frete)", "Markup (receita)",
                         "Margem Pix", "Margem cartão 6x", "Margem no mix",
                         "Margem após tributos e mediação"], rows)
base = carteira(CENARIOS["3. Base"])
ADOC = [0.5, 1.0, 1.5, 2.0]
MKS = [0.12, 0.20, 0.30, 0.40]
rows = []
for a in ADOC:
    pf = deepcopy(PERFIS)
    for v in pf.values():
        v["loja_pct"] = min(v["loja_pct"] * a, 1)
    rows.append([f"{num(a, 1)}× a adoção base"] + [brl(carteira(CENARIOS["3. Base"], dict(p, markup=m), pf)["loja"] / 12)
                                                   for m in MKS])
T["t_loja_mat"] = tabela(["Adoção da loja (Base)"] + [f"Markup {pct(m, 0)}" for m in MKS], rows)
T["loja_share_base"] = pct(base["loja"] / base["bruta"], 0)
T["loja_margem_share"] = pct((base["loja"] * (1 - p["tributos"]) - base["loja_custo"]) / base["margem"], 0)
T["loja_mes_base"] = brl(base["loja"] / 12)

# seção 8: carteiras
def detalhe(cnt):
    r = carteira(cnt)
    rows = []
    for k, d in r["por"].items():
        if not d["n"]:
            continue
        rows.append([f"{k} — {PERFIS[k]['nome']}", num(d["n"]), num(d["eventos"] / 12, 1), num(d["eventos"]),
                     num(d["inscritos"]), brl(d["gmv"] / d["pagos"]), brl(d["gmv"] / 12), brl(d["gmv"]),
                     brl(d["bruta"] / 12), brl(d["bruta"]), brl(d["margem"] / 12), pct(d["margem"] / r["margem"], 0)])
    rows.append([b("Total"), b(num(r["clientes"])), b(num(r["eventos"] / 12, 1)), b(num(r["eventos"])),
                 b(num(r["inscritos"])), b(brl(r["gmv"] / r["pagos"])), b(brl(r["gmv"] / 12)), b(brl(r["gmv"])),
                 b(brl(r["bruta"] / 12)), b(brl(r["bruta"])), b(brl(r["margem"] / 12)), b("100%")])
    return tabela(["Perfil", "Clientes", "Eventos/mês", "Eventos/ano", "Inscritos/ano", "Ticket médio",
                   "GMV/mês", "GMV/ano", "Receita bruta/mês", "Receita bruta/ano", "Margem contrib./mês",
                   "% da margem"], rows)


for i, cnt in enumerate(CARTEIRAS.values()):
    T[f"t_carteira_{i}"] = detalhe(cnt)
T["t_carteiras_resumo"] = resumo_cenarios(CARTEIRAS, mensal=True)
ex = carteira(CARTEIRAS["Exemplo (100/30/10/5)"])
T["ex_c_share"] = pct(ex["por"]["C"]["margem"] / ex["margem"], 0)
T["ex_a_share"] = pct(ex["por"]["A"]["margem"] / ex["margem"], 0)

# seção 9: números mágicos
rows, rows2 = [], []
for nome, meta in METAS:
    k = meta * 12 / base["bruta"]
    rows.append([nome, num(base["clientes"] * k), num(base["eventos"] * k / 12), num(base["inscritos"] * k / 12),
                 num(base["pagos"] * k / 12), brl(base["gmv"] / base["pagos"]), brl(base["gmv"] * k / 12),
                 brl(base["margem"] * k / 12)])
    rows2.append([nome] + [num(meta * 12 / cliente(pf)["bruta"]) for pf in PERFIS.values()]
                 + [brl(base["gmv"] * k / 12), brl(meta * 12 / base["margem"] * base["gmv"] / 12)])
T["t_magicos"] = tabela(["Meta de receita bruta", "Clientes", "Eventos/mês", "Inscritos/mês", "Ingressos pagos/mês",
                         "Ticket médio", "GMV/mês", "Margem contrib./mês"], rows)
T["t_magicos_perfil"] = tabela(["Meta (receita bruta)", "Só A", "Só B", "Só C", "Só D", "Só E", "Só F",
                                "GMV/mês no mix Base", "GMV/mês se a meta fosse de margem de contribuição"], rows2)
rows = []
for nome, meta in METAS:
    k = meta * 12 / base["margem"]
    rows.append([nome, num(base["clientes"] * k), num(base["eventos"] * k / 12), num(base["pagos"] * k / 12),
                 brl(base["gmv"] * k / 12), brl(base["bruta"] * k / 12)])
T["t_magicos_margem"] = tabela(["Meta de margem de contribuição", "Clientes", "Eventos/mês", "Ingressos pagos/mês",
                                "GMV/mês", "Receita bruta (faturamento)/mês"], rows)
T["base_take"] = pct(base["bruta"] / base["gmv"], 2)
T["base_take_liq"] = pct(base["margem"] / base["gmv"], 2)
T["base_mult"] = num(base["gmv"] / base["bruta"], 0)
T["base_mult_m"] = num(base["gmv"] / base["margem"], 0)
T["base_clientes"] = num(base["clientes"])
T["base_bruta_mes"] = brl(base["bruta"] / 12)
T["base_margem_mes"] = brl(base["margem"] / 12)

# seção 10: recorrência
REC = dict(inscritos=300, pct_pago=0.85, ticket=80, ipp=1.5, loja_pct=0.25, loja_gasto=1000)
RETS = [0.30, 0.50, 0.70, 0.85]
rows, rows2 = [], []
for ev, meses, pico in [(1, 2, 0.50), (4, 8, 0.125), (12, 12, 1 / 12), (24, 12, 1 / 12)]:
    c = cliente(dict(REC, eventos=ev))
    cp = cliente(dict(REC, eventos=ev), plano="pro")
    rows.append([ev, brl(c["gmv"]), "Premium" if c["premium"] else "Pro", brl(cp["margem"]), brl(c["bruta"]),
                 brl(c["margem"]), brl(c["margem"] / 12), num(100e3 * 12 / c["bruta"]), f"{meses} de 12", pct(pico, 0)])
    rows2.append([ev] + [brl(c["margem"] / (1 - r)) for r in RETS])
T["t_rec"] = tabela(["Eventos/ano", "GMV/ano", "Plano racional", "Margem/ano se ficar no Pro",
                     "Receita bruta/ano", "Margem contrib./ano", "Margem/mês",
                     "Clientes p/ R$ 100 mil/mês de receita", "Meses com venda (PREMISSA)", "Peso do maior mês"], rows)
T["t_ltv"] = tabela(["Eventos/ano"] + [f"Retenção anual {pct(r, 0)} (vida {num(1 / (1 - r), 1)} anos)" for r in RETS],
                    rows2)

# seção 11: concentração
CONC = {"1.000 pequenos (A)": dict(A=1000), "100 médios (B)": dict(B=100), "10 grandes (C)": dict(C=10),
        "Mix: 400 A + 40 B + 4 C": dict(A=400, B=40, C=4)}
rows = []
for nome, cnt in CONC.items():
    r = carteira(cnt)
    ordem = sorted([cliente(PERFIS[k])["margem"] for k, n in cnt.items() for _ in range(n)], reverse=True)
    acc, n50 = 0, 0
    for v in ordem:
        acc += v
        n50 += 1
        if acc >= r["margem"] / 2:
            break
    rows.append([nome, brl(r["bruta"]), brl(r["margem"]), brl(r["margem"] / 12), num(r["eventos"]),
                 num(r["inscritos"]), brl(r["gmv"]), pct(r["margem"] / r["gmv"], 2), pct(ordem[0] / r["margem"], 1),
                 num(n50), pct((r["mensalidade"] + r["loja"]) / r["bruta"], 0)])
T["t_conc"] = tabela(["Carteira", "Receita bruta/ano", "Margem contrib./ano", "Margem/mês", "Eventos/ano",
                      "Inscritos/ano", "GMV/ano", "Margem % do GMV", "Peso do maior cliente (margem)",
                      "Clientes = 50% da margem", "% não transacional (mensalidade + loja)"], rows)

# seção 12: unit economics (retenção PREMISSA 60%)
RET = 0.60
rows = []
for k, pf in PERFIS.items():
    c = cliente(pf)
    ltv = c["margem"] / (1 - RET)
    rows.append([k, brl(c["bruta"] / 12), brl(c["margem"] / 12), brl(c["bruta"] / pf["eventos"]),
                 brl(c["margem"] / c["inscritos"], 2), pct(c["bruta"] / c["gmv"], 2), pct(c["margem"] / c["gmv"], 2),
                 pct(c["margem"] / c["bruta"], 0), brl(ltv), brl(ltv / 3), brl(c["margem"])])
rows.append([b("Base (mix)"), brl(base["bruta"] / 12 / base["clientes"]), brl(base["margem"] / 12 / base["clientes"]),
             brl(base["bruta"] / base["eventos"]), brl(base["margem"] / base["inscritos"], 2),
             pct(base["bruta"] / base["gmv"], 2), pct(base["margem"] / base["gmv"], 2),
             pct(base["margem"] / base["bruta"], 0), brl(base["margem"] / base["clientes"] / (1 - RET)),
             brl(base["margem"] / base["clientes"] / (1 - RET) / 3), brl(base["margem"] / base["clientes"])])
T["t_unit"] = tabela(["Perfil", "ARPU/mês (bruto)", "Margem/mês por cliente", "Receita/evento",
                      "Margem/inscrito", "Take rate bruto", "Margem % do GMV", "MC %",
                      "LTV (margem, ret. 60%)", "CAC máx. (LTV/CAC = 3)", "CAC máx. (payback 12 meses)"], rows)

# seção 13: sensibilidade sobre o cenário Base
VAR = [-0.5, -0.25, -0.10, 0.10, 0.25, 0.50]


def perf_scale(campo):
    def f(x):
        pf = deepcopy(PERFIS)
        for v in pf.values():
            v[campo] = {"loja_pct": min(v[campo] * x, 1), "ipp": max(v[campo] * x, 1)}.get(campo, v[campo] * x)
        return carteira(CENARIOS["3. Base"], perfis=pf)
    return f


def p_scale(*campos):
    return lambda x: carteira(CENARIOS["3. Base"], p=dict(P, **{c: P[c] * x for c in campos}))


def clientes_scale(x):
    return {k: base[k] * x for k in ("bruta", "margem")}


def ret_scale(x):
    r = min(RET * x, 0.95)  # LTV ∝ 1/(1-retenção)
    k = (1 - RET) / (1 - r)
    return {"bruta": base["bruta"] * k, "margem": base["margem"] * k}


def cartao_scale(x):  # participação do cartão (à vista + parcelado) sobe/desce, Pix compensa
    card = min((P["mix_cartao"] + P["mix_parcelado"]) * x, 1)
    f = card / (P["mix_cartao"] + P["mix_parcelado"])
    return carteira(CENARIOS["3. Base"], p=dict(P, mix_cartao=P["mix_cartao"] * f,
                                                 mix_parcelado=P["mix_parcelado"] * f, mix_pix=1 - card))


SENS = [("Número de clientes", clientes_scale), ("Eventos por cliente", perf_scale("eventos")),
        ("Participantes por evento", perf_scale("inscritos")), ("Ticket médio", perf_scale("ticket")),
        ("Ingressos por pedido", perf_scale("ipp")),
        ("Taxa da plataforma (Pro e Premium)", p_scale("taxa_pro", "taxa_premium")),
        ("Recorrência (retenção anual → LTV)", ret_scale),
        ("Custo de processamento GeffinPay (todas as tarifas)", p_scale("gw_pix", "gw_card_fixo", "gw_card", "gw_parc")),
        ("Participação do cartão no mix", cartao_scale),
        ("Adoção da loja", perf_scale("loja_pct")), ("Markup da loja", p_scale("markup"))]
rr, rm = [], []
for nome, fn in SENS:
    res = [fn(1 + v) for v in VAR]
    rr.append([nome] + [dpct(r["bruta"] / base["bruta"] - 1) for r in res])
    rm.append([nome] + [dpct(r["margem"] / base["margem"] - 1) for r in res])
H = ["Variável"] + [dpct(v) for v in VAR]
T["t_sens_r"] = tabela(H, rr)
T["t_sens_m"] = tabela(H, rm)

# seção 14: riscos quantificados
rows = []
for nome, cnt in CENARIOS.items():
    r = carteira(cnt)
    rows.append([nome, brl(r["gmv"] / 12), brl(r["gmv"] / 12 * p["pct_cartao_d30"] * 23 / 30),
                 brl(r["gateway"] / 12), pct(r["gateway"] / r["taxa"], 0), brl(r["desconto_premium"] / 12),
                 brl(r["trib"] / 12 - (r["taxa"] - r["gateway"] + r["mensalidade"] + r["antecip"] + r["loja"])
                     * p["tributos"] / 12)])
T["t_riscos_q"] = tabela(["Cenário", "GMV/mês", "Capital de giro se cartão liquidar em D+30",
                          "Custo gateway/mês (agora da plataforma)", "Gateway % da taxa cobrada",
                          "Taxa que o Premium deixa de cobrar/mês (líquido da mensalidade)",
                          "Tributo extra por faturar o processamento/mês"], rows)

# seção 15: consolidado
rows_m, rows_a = [], []
for nome, cnt in CENARIOS.items():
    r = carteira(cnt)
    rows_m.append([nome, num(r["clientes"]), num(r["eventos"] / 12), num(r["inscritos"] / 12), brl(r["gmv"] / 12),
                   brl(r["bruta"] / 12), brl(r["trib"] / 12), brl(r["liq"] / 12), brl(r["cv"] / 12),
                   brl(r["margem"] / 12)])
    rows_a.append([nome, num(r["clientes"]), num(r["eventos"]), num(r["inscritos"]), brl(r["gmv"]),
                   brl(r["bruta"]), brl(r["trib"] + r["cv"]), brl(r["margem"]), pct(r["margem"] / r["bruta"], 0),
                   pct(r["margem"] / r["gmv"], 2), pct(r["mensalidade"] / r["bruta"], 0),
                   pct(r["antecip"] / r["bruta"], 0), pct(r["loja"] / r["bruta"], 0)])
T["t_final_m"] = tabela(["Cenário", "Clientes ativos", "Eventos", "Inscritos", "GMV", "Receita bruta", "Tributos",
                         "Receita líquida", "Custos variáveis (inclui gateway)",
                         "Margem contrib. (= teto de custo fixo)"], rows_m)
T["t_final_a"] = tabela(["Cenário", "Clientes", "Eventos", "Inscritos", "GMV", "Receita bruta",
                         "Custos (tributos + variáveis)", "Margem contrib.", "MC %", "Margem % do GMV",
                         "% mensalidade", "% antecipação", "% loja"], rows_a)

# seção 16: estágios (meta = receita bruta)
rows = []
for nome, meta in METAS[:5]:
    k = meta * 12 / base["bruta"]
    rows.append([nome, num(base["clientes"] * k), num((base["por"]["C"]["n"] + base["por"]["D"]["n"]) * k, 0),
                 num(base["eventos"] * k / 12), num(base["pagos"] * k / 12), brl(base["gmv"] * k / 12),
                 brl(base["loja"] * k / 12), brl(base["margem"] * k / 12)])
T["t_estagios"] = tabela(["Meta (receita bruta)", "Clientes (mix Base)", "…dos quais grandes + corporativos",
                          "Eventos/mês", "Ingressos pagos/mês", "GMV/mês", "…dos quais receita da loja/mês",
                          "Margem contrib./mês"], rows)

# comparação com a versão anterior do preço
rows = []
for nome, cnt in CENARIOS.items():
    o, n = carteira(cnt, P_ANTIGO), carteira(cnt)
    sem_loja = n["margem"] - (n["loja"] * (1 - p["tributos"]) - n["loja_custo"])
    rows.append([nome, brl(o["bruta"] / 12), brl(n["bruta"] / 12), dpct(n["bruta"] / o["bruta"] - 1),
                 brl(o["margem"] / 12), brl(sem_loja / 12), brl(n["margem"] / 12), dpct(n["margem"] / o["margem"] - 1),
                 pct(o["margem"] / o["gmv"], 2), pct(n["margem"] / n["gmv"], 2)])
T["t_versoes"] = tabela(["Cenário", "Receita bruta/mês antes", "Receita bruta/mês agora", "Δ receita",
                         "Margem/mês antes", "Margem/mês agora só ingressos", "Margem/mês agora com loja",
                         "Δ margem", "Margem % GMV antes", "Margem % GMV agora"], rows)
rows = []
for k, pf in PERFIS.items():
    o, n = cliente(pf, P_ANTIGO), cliente(pf)
    rows.append([f"{k} — {pf['nome']}", "Premium" if o["premium"] else "Pro", "Premium" if n["premium"] else "Pro",
                 brl(o["margem"]), brl(n["margem"]), dpct(n["margem"] / o["margem"] - 1)])
T["t_versoes_perfil"] = tabela(["Perfil", "Plano antes", "Plano agora", "Margem/ano antes", "Margem/ano agora",
                                "Δ"], rows, ["---", ":---:", ":---:", "---:", "---:", "---:"])
rows = []
for t in [10, 30, 60, 100, 300]:
    fo = max(0.049 * t, 0.99)
    rows.append([brl(t), brl(t + fo + 2.49, 2), brl((t + fo + 0.49) / (1 - 0.0399), 2),
                 brl((t + fo + 0.49) / (1 - 0.0449), 2), b(brl(t + fee(t, p["taxa_pro"]), 2))])
T["t_comprador"] = tabela(["Ingresso (1 por pedido)", "Antes: Pix", "Antes: cartão à vista", "Antes: 2x–6x",
                           "Agora: qualquer meio"], rows)
ob = carteira(CENARIOS["3. Base"], P_ANTIGO)
T["old_base_bruta"] = brl(ob["bruta"] / 12)
T["old_base_margem"] = brl(ob["margem"] / 12)
T["d_base_margem"] = dpct(base["margem"] / ob["margem"] - 1)
T["d_base_bruta"] = dpct(base["bruta"] / ob["bruta"] - 1)

# ---------------------------------------------------------------- SAÍDA
if __name__ == "__main__":
    import sys
    # conferência com os números do modelo de negócios (seções 5.1, 6.2, 6.3 e 8.14)
    assert round(fee(10, P["taxa_pro"]), 2) == 2.99 and round(fee(100, P["taxa_pro"]), 2) == 6.90
    assert round(P["min_pedido"] / P["taxa_pro"], 2) == 43.33 and round(P["min_pedido"] / P["taxa_premium"], 2) == 50.68
    assert round(P["mens_premium"] / (P["taxa_pro"] - P["taxa_premium"])) == 39_700
    assert round(6.90 - gw(106.90, meio="cartao"), 2) == 2.14 and round(6.90 - gw(106.90, meio="parcelado"), 2) == 1.61
    assert round(20.70 - gw(320.70, meio="parcelado"), 2) == 5.81
    assert round(175 - gw(715, meio="parcelado"), 2) == 142.41  # 200 crachás, cartão 6x
    assert round(ob["bruta"] / 12) == 174_922  # versão anterior do documento, cenário Base
    if "--debug" in sys.argv:
        for k, v in T.items():
            print(f"\n## {k}\n{v}")
    else:
        here = Path(__file__).parent
        tpl = (here / "simulacao_template.md").read_text()
        falta = set(re.findall(r"\{\{(\w+)\}\}", tpl)) - T.keys()
        assert not falta, f"placeholders sem valor: {falta}"
        out = re.sub(r"\{\{(\w+)\}\}", lambda m: T[m.group(1)], tpl)
        (here / "Simulações financeiras — plataforma de eventos e ingressos.md").write_text(out)
        print("ok")
