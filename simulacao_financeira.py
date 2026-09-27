"""Simulações financeiras da plataforma de eventos.

Uso: python3 simulacao_financeira.py
Gera "Simulações financeiras — plataforma de eventos e ingressos.md" nesta pasta.

Tudo que está em P e PERFIS é PREMISSA editável, exceto o que vem marcado como
"modelo" (preço definido no documento de modelo de negócios). Altere e rode de novo.
"""
from copy import deepcopy
from pathlib import Path
import re

# ---------------------------------------------------------------- PREMISSAS
P = {
    # modelo (seção 5 do modelo de negócios) — não alterar sem decisão de preço
    "taxa_pro": 0.049,         # modelo: 4,9% por ingresso pago
    "min_pro": 0.99,           # modelo: mínimo R$ 0,99 por ingresso (Pro)
    "taxa_premium": 0.029,     # modelo: 2,9% sem mínimo
    "mens_premium": 497.0,     # modelo: R$ 497/mês no plano anual
    "mens_premium_mensal": 597.0,  # modelo: R$ 597 no plano mensal
    "antecip_pro": 0.0199,     # modelo: antecipação D+1, Pro
    "antecip_prem": 0.0149,    # modelo: antecipação D+1, Premium
    # PREMISSAS (não constam do modelo)
    "reembolso": 0.03,         # % dos ingressos reembolsados até D+7 (taxa devolvida)
    "pct_antecipado": 0.10,    # % do GMV que os produtores antecipam
    "funding": 0.002,          # custo de funding da antecipação (~1%/mês x 6 dias)
    "tributos": 0.0865,        # PIS 0,65% + COFINS 3% + ISS 5% (lucro presumido)
    "custo_inscrito": 0.05,    # e-mails, armazenamento, QR, por inscrito
    "custo_evento_pro": 10.0,  # suporte/IA por evento (Grátis/Pro)
    "custo_evento_prem": 250.0,  # plantão no dia + IA ilimitada, por evento Premium
    "chargeback": 0.0005,      # perda de chargeback não recuperada do produtor, % GMV
    # só para estimar o processamento pago pelo comprador/produtor (não é receita)
    "ing_por_pedido": 1.5,
    "mix_pix": 0.50, "mix_cartao": 0.35, "mix_parcelado": 0.15,
    "pct_cartao_d30": 0.50,    # parte do GMV em cartão (capital de giro se GeffinPay liquidar D+30)
}

# eventos/ano por cliente, inscritos por evento, % de inscritos pagantes, ticket médio pago
PERFIS = {
    "A": dict(nome="Pequeno organizador", eventos=3, inscritos=150, pct_pago=0.80, ticket=40),
    "B": dict(nome="Organizador médio", eventos=6, inscritos=600, pct_pago=0.85, ticket=80),
    "C": dict(nome="Grande produtor", eventos=10, inscritos=5000, pct_pago=0.95, ticket=150),
    "D": dict(nome="Corporativo / congresso", eventos=4, inscritos=800, pct_pago=0.85, ticket=450),
    "E": dict(nome="Comunidade / meetup", eventos=12, inscritos=80, pct_pago=0.30, ticket=25),
    "F": dict(nome="Festas e casas com promoters", eventos=12, inscritos=1000, pct_pago=1.00, ticket=60),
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
KEYS = ["eventos", "inscritos", "pagos", "gmv", "taxa", "mensalidade", "antecip", "bruta",
        "trib", "liq", "cv", "margem", "desconto_premium", "premium"]


def taxa_pro(t, p=P):
    """Receita Pro por ingresso = max(preço x 4,9%, R$ 0,99)."""
    return max(t * p["taxa_pro"], p["min_pro"])


def cliente(pf, p=P, plano=None):
    """Métricas anuais de 1 cliente. Premium escolhido se sair mais barato para ele."""
    ev, t = pf["eventos"], pf["ticket"]
    inscritos = ev * pf["inscritos"]
    pagos = inscritos * pf["pct_pago"]
    gmv = pagos * t
    t_pro = pagos * taxa_pro(t, p)
    t_prem = pagos * t * p["taxa_premium"]
    mens = 12 * p["mens_premium"]
    premium = plano == "premium" if plano else t_prem + mens < t_pro
    taxa = (t_prem if premium else t_pro) * (1 - p["reembolso"])
    mensal = mens if premium else 0.0
    antecipado = gmv * p["pct_antecipado"]
    antecip = antecipado * (p["antecip_prem"] if premium else p["antecip_pro"])
    bruta = taxa + mensal + antecip
    trib = bruta * p["tributos"]
    cv = (inscritos * p["custo_inscrito"]
          + ev * (p["custo_evento_prem"] if premium else p["custo_evento_pro"])
          + gmv * p["chargeback"] + antecipado * p["funding"])
    return dict(eventos=ev, inscritos=inscritos, pagos=pagos, gmv=gmv, taxa=taxa,
                mensalidade=mensal, antecip=antecip, bruta=bruta, trib=trib, liq=bruta - trib,
                cv=cv, margem=bruta - trib - cv, premium=1 if premium else 0,
                desconto_premium=(t_pro - t_prem - mens) * (1 - p["reembolso"]) if premium else 0.0)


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


def processamento(t, n_pagos, p=P):
    """Custo GeffinPay total do evento (pago pelo comprador ou produtor, repasse ao custo)."""
    ipp = p["ing_por_pedido"]
    base = ipp * t
    fee = ipp * taxa_pro(t, p)
    card = lambda pct: (base + fee + 0.49) / (1 - pct) - base - fee
    por_pedido = p["mix_pix"] * 2.49 + p["mix_cartao"] * card(0.0399) + p["mix_parcelado"] * card(0.0449)
    return por_pedido * n_pagos / ipp


# ---------------------------------------------------------------- FORMATAÇÃO BR
def num(v, d=0):
    s = f"{v:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def brl(v, d=0):
    if abs(v) >= 1e6:
        return f"R$ {num(v / 1e6, 2)} mi"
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


# ---------------------------------------------------------------- TABELAS
T = {}  # placeholders {{nome}} do template
p = P

# seção 2: taxa efetiva
T["t_taxa_efetiva"] = tabela(
    ["Ticket", "Pro: receita/ingresso", "Pro: take rate", "Premium: receita/ingresso (sem mensalidade)",
     "Premium: take rate"],
    [[brl(t, 2), brl(taxa_pro(t), 2), pct(taxa_pro(t) / t, 2), brl(t * p["taxa_premium"], 2), pct(p["taxa_premium"], 1)]
     for t in [5, 10, 15, 20, 20.20, 30, 50, 100, 300, 1000]])
T["min_breakeven"] = brl(p["min_pro"] / p["taxa_pro"], 2)
T["prem_be_anual"] = brl(p["mens_premium"] / (p["taxa_pro"] - p["taxa_premium"]))
T["prem_be_mensal"] = brl(p["mens_premium_mensal"] / (p["taxa_pro"] - p["taxa_premium"]))
T["prem_be_ano"] = brl(12 * p["mens_premium"] / (p["taxa_pro"] - p["taxa_premium"]))

# seção 3: perfis
rows = []
for k, pf in PERFIS.items():
    c = cliente(pf)
    rows.append([f"{k} — {pf['nome']}", pf["eventos"], num(pf["inscritos"]), pct(pf["pct_pago"], 0),
                 brl(pf["ticket"]), brl(c["gmv"]), "Premium" if c["premium"] else "Pro",
                 brl(c["bruta"]), pct(c["bruta"] / c["gmv"], 2), brl(c["margem"]),
                 brl(c["bruta"] / pf["eventos"])])
T["t_perfis"] = tabela(["Perfil", "Eventos/ano", "Inscritos/evento", "% pagos", "Ticket",
                        "GMV/ano", "Plano", "Receita bruta/ano", "Take rate", "Margem contrib./ano",
                        "Receita/evento"], rows, ["---"] + ["---:"] * 5 + [":---:"] + ["---:"] * 4)

rows = []
for k, pf in PERFIS.items():
    pro, prem = cliente(pf, plano="pro"), cliente(pf, plano="premium")
    rows.append([f"{k}", brl(pro["bruta"]), brl(prem["bruta"]), brl(pro["bruta"] - prem["bruta"]),
                 "Premium" if prem["bruta"] < pro["bruta"] else "Pro"])
T["t_perfis_plano"] = tabela(["Perfil", "Receita se Pro", "Receita se Premium",
                              "Diferença (Pro − Premium)", "Plano racional p/ o cliente"], rows)


def resumo_cenarios(cens, mensal=False):
    rows = []
    div = 12 if mensal else 1
    for nome, cnt in cens.items():
        r = carteira(cnt)
        rows.append([nome, num(r["clientes"]), num(r["eventos"] / div), num(r["inscritos"] / r["eventos"]),
                     num(r["inscritos"] / div), num(r["pagos"] / div), brl(r["gmv"] / r["pagos"]),
                     brl(r["gmv"] / div), brl(r["bruta"] / div), brl(r["trib"] / div), brl(r["liq"] / div),
                     brl(r["cv"] / div), brl(r["margem"] / div), pct(r["margem"] / r["bruta"], 0)])
    return tabela(["Cenário", "Clientes", "Eventos", "Inscritos/evento", "Inscritos", "Ingressos pagos",
                   "Ticket médio", "GMV", "Receita bruta", "Tributos", "Receita líquida",
                   "Custos variáveis", "Margem contrib.", "MC %"], rows)


T["t_cenarios_mix"] = tabela(["Cenário"] + [f"{k}" for k in PERFIS] + ["Total"],
                             [[n] + [num(c.get(k, 0)) for k in PERFIS] + [num(sum(c.values()))]
                              for n, c in CENARIOS.items()])
T["t_cenarios_ano"] = resumo_cenarios(CENARIOS)
T["t_cenarios_mes"] = resumo_cenarios(CENARIOS, mensal=True)

# seção 5: por inscritos
TK = 80
rows = []
for n in [100, 500, 1_000, 5_000, 10_000, 50_000, 100_000, 500_000, 1_000_000]:
    g = n * TK
    rows.append([num(n), brl(TK), brl(g), brl(n * taxa_pro(TK)), brl(n * TK * p["taxa_premium"] + p["mens_premium"]),
                 brl(n * taxa_pro(TK) * (1 - p["reembolso"]) * (1 - p["tributos"]))])
T["t_inscritos"] = tabela(["Ingressos pagos", "Ticket médio", "Volume (GMV)", "Receita Pro (4,9%)",
                           "Receita Premium (2,9% + R$ 497, 1 cliente/mês)", "Pro após reembolsos e tributos"], rows)

# seção 6: matriz ticket x volume
TICKETS = [10, 20, 50, 100, 200, 500, 1000]
VOLS = [100, 500, 1_000, 5_000, 10_000, 50_000, 100_000]
T["t_matriz"] = tabela(["Ingressos pagos"] + [f"Ticket {brl(t)}" for t in TICKETS],
                       [[num(n)] + [brl(n * taxa_pro(t)) for t in TICKETS] for n in VOLS]
                       + [["**Receita por ingresso**"] + [f"**{brl(taxa_pro(t), 2)}**" for t in TICKETS]]
                       + [["**Take rate efetivo**"] + [f"**{pct(taxa_pro(t) / t, 2)}**" for t in TICKETS]])
T["t_matriz_prem"] = tabela(["Ingressos pagos/mês"] + [f"Ticket {brl(t)}" for t in TICKETS],
                            [[num(n)] + [f"{brl(n * t * p['taxa_premium'] + p['mens_premium'])}"
                                         + (" ✱" if n * t * p["taxa_premium"] + p["mens_premium"] > n * taxa_pro(t) else "")
                                         for t in TICKETS] for n in VOLS])

# seção 7: eventos
EVENTOS = [("Meetup pago", 100, 20), ("Workshop", 200, 100), ("Conferência", 1_000, 150),
           ("Congresso", 5_000, 300), ("Grande evento", 20_000, 500), ("Meetup a R$ 10", 100, 10)]
rows = []
for nome, n, t in EVENTOS:
    for plano in ("pro", "premium"):
        pf = dict(eventos=1, inscritos=n, pct_pago=1.0, ticket=t)
        pe = dict(p, mens_premium=p["mens_premium_mensal"] / 12)  # 1 mês de plano mensal
        c = cliente(pf, pe, plano)
        if plano == "premium" and c["taxa"] + c["mensalidade"] >= n * taxa_pro(t) * (1 - p["reembolso"]):
            continue  # Premium só aparece quando sai mais barato para o produtor
        proc = processamento(t, n)
        rows.append([f"{nome} ({num(n)} × {brl(t)})", plano.capitalize(), brl(c["gmv"]), brl(c["bruta"]),
                     pct(c["bruta"] / c["gmv"], 2), brl(proc) + f" ({pct(proc / c['gmv'])})",
                     brl(c["trib"]), brl(c["liq"]), brl(c["cv"]), brl(c["margem"]), pct(c["margem"] / c["bruta"], 0)])
T["t_eventos"] = tabela(["Evento", "Plano", "GMV", "Receita bruta", "Take rate",
                         "Processamento GeffinPay (repasse, não é receita)", "Tributos", "Receita líquida",
                         "Custos variáveis", "Margem contrib.", "MC %"], rows,
                        ["---", ":---:"] + ["---:"] * 9)

# seção 8: carteiras
def detalhe(cnt):
    r = carteira(cnt)
    rows = []
    for k, d in r["por"].items():
        if not d["n"]:
            continue
        rows.append([f"{k} — {PERFIS[k]['nome']}", num(d["n"]), num(d["eventos"] / 12, 1), num(d["eventos"]),
                     num(d["inscritos"]), brl(d["gmv"] / d["pagos"]), brl(d["gmv"] / 12), brl(d["gmv"]),
                     brl(d["bruta"] / 12), brl(d["bruta"]), pct(d["bruta"] / r["bruta"], 0)])
    rows.append(["**Total**", f"**{num(r['clientes'])}**", f"**{num(r['eventos'] / 12, 1)}**", f"**{num(r['eventos'])}**",
                 f"**{num(r['inscritos'])}**", f"**{brl(r['gmv'] / r['pagos'])}**", f"**{brl(r['gmv'] / 12)}**",
                 f"**{brl(r['gmv'])}**", f"**{brl(r['bruta'] / 12)}**", f"**{brl(r['bruta'])}**", "**100%**"])
    return tabela(["Perfil", "Clientes", "Eventos/mês", "Eventos/ano", "Inscritos/ano", "Ticket médio",
                   "GMV/mês", "GMV/ano", "Receita/mês", "Receita/ano", "% da receita"], rows)


for i, (nome, cnt) in enumerate(CARTEIRAS.items()):
    T[f"t_carteira_{i}"] = detalhe(cnt)
T["t_carteiras_resumo"] = resumo_cenarios(CARTEIRAS, mensal=True)

# seção 9: números mágicos
base = carteira(CENARIOS["3. Base"])
rows, rows2 = [], []
for nome, meta in METAS:
    k = meta * 12 / base["bruta"]
    rows.append([nome, num(base["clientes"] * k), num(base["eventos"] * k / 12), num(base["inscritos"] * k / 12),
                 num(base["pagos"] * k / 12), brl(base["gmv"] / base["pagos"]), brl(base["gmv"] * k / 12),
                 brl(base["margem"] * k / 12)])
    rows2.append([nome] + [num(meta * 12 / cliente(pf)["bruta"]) for pf in PERFIS.values()]
                 + [brl(meta / (p["taxa_pro"] * (1 - p["reembolso"]))), brl(meta * 12 / base["bruta"] * base["gmv"] / 12)])
T["t_magicos"] = tabela(["Meta de receita bruta", "Clientes", "Eventos/mês", "Inscritos/mês", "Ingressos pagos/mês",
                         "Ticket médio", "GMV/mês", "Margem contrib./mês"], rows)
T["t_magicos_perfil"] = tabela(["Meta", "Só A", "Só B", "Só C", "Só D", "Só E", "Só F",
                                "GMV/mês se só taxa Pro (ticket ≥ R$ 20,20, sem antecipação)", "GMV/mês no mix Base"], rows2)
T["base_take"] = pct(base["bruta"] / base["gmv"], 2)
T["base_clientes"] = num(base["clientes"])
T["base_bruta_mes"] = brl(base["bruta"] / 12)

# seção 10: recorrência
REC = dict(inscritos=300, pct_pago=0.85, ticket=80)
RETS = [0.30, 0.50, 0.70, 0.85]
rows, rows2 = [], []
for ev, meses, pico in [(1, 2, 0.50), (4, 8, 0.125), (12, 12, 1 / 12), (24, 12, 1 / 12)]:
    c = cliente(dict(REC, eventos=ev))
    cp = cliente(dict(REC, eventos=ev), plano="pro")
    rows.append([ev, brl(c["gmv"]), "Premium" if c["premium"] else "Pro", brl(cp["bruta"]), brl(c["bruta"]),
                 brl(c["bruta"] / 12), brl(c["margem"]), num(100e3 * 12 / c["bruta"]), f"{meses} de 12", pct(pico, 0)])
    rows2.append([ev] + [brl(c["margem"] / (1 - r)) for r in RETS])
T["t_rec"] = tabela(["Eventos/ano", "GMV/ano", "Plano racional", "Receita/ano se ficar no Pro",
                     "Receita/ano (plano racional)", "ARPU/mês", "Margem contrib./ano",
                     "Clientes p/ R$ 100 mil/mês", "Meses com venda (PREMISSA)", "Peso do maior mês"], rows)
T["t_ltv"] = tabela(["Eventos/ano"] + [f"Retenção anual {pct(r, 0)} (vida {num(1 / (1 - r), 1)} anos)" for r in RETS], rows2)

# seção 11: concentração
CONC = {"1.000 pequenos (A)": dict(A=1000), "100 médios (B)": dict(B=100), "10 grandes (C)": dict(C=10),
        "Mix: 400 A + 40 B + 4 C": dict(A=400, B=40, C=4)}
rows = []
for nome, cnt in CONC.items():
    r = carteira(cnt)
    maior = max(cliente(PERFIS[k])["bruta"] for k in cnt)
    ordem = sorted([cliente(PERFIS[k])["bruta"] for k, n in cnt.items() for _ in range(n)], reverse=True)
    acc, n50 = 0, 0
    for v in ordem:
        acc += v; n50 += 1
        if acc >= r["bruta"] / 2:
            break
    rows.append([nome, brl(r["bruta"]), brl(r["bruta"] / 12), num(r["eventos"]), num(r["inscritos"]), brl(r["gmv"]),
                 pct(r["bruta"] / r["gmv"], 2), pct(maior / r["bruta"], 1), num(n50), pct(r["mensalidade"] / r["bruta"], 0)])
T["t_conc"] = tabela(["Carteira", "Receita/ano", "Receita/mês", "Eventos/ano", "Inscritos/ano", "GMV/ano",
                      "Take rate", "Peso do maior cliente", "Clientes = 50% da receita", "% recorrente (mensalidade)"], rows)

# seção 12: unit economics por perfil (retenção PREMISSA 60%)
RET = 0.60
rows = []
for k, pf in PERFIS.items():
    c = cliente(pf)
    ltv = c["margem"] / (1 - RET)
    rows.append([k, brl(c["bruta"] / 12), brl(c["bruta"] / pf["eventos"]), brl(c["bruta"] / c["inscritos"], 2),
                 pct(c["bruta"] / c["gmv"], 2), pct(c["margem"] / c["bruta"], 0), brl(ltv), brl(ltv / 3), brl(c["margem"])])
rows.append(["**Base (mix)**", brl(base["bruta"] / 12 / base["clientes"]), brl(base["bruta"] / base["eventos"]),
             brl(base["bruta"] / base["inscritos"], 2), pct(base["bruta"] / base["gmv"], 2), pct(base["margem"] / base["bruta"], 0),
             brl(base["margem"] / base["clientes"] / (1 - RET)), brl(base["margem"] / base["clientes"] / (1 - RET) / 3),
             brl(base["margem"] / base["clientes"])])
T["t_unit"] = tabela(["Perfil", "ARPU/mês", "Receita/evento", "Receita/inscrito", "Take rate efetivo", "MC %",
                      "LTV (margem, ret. 60%)", "CAC máx. (LTV/CAC = 3)", "CAC máx. (payback 12 meses)"], rows)

# seção 13: sensibilidade sobre o cenário Base
VAR = [-0.5, -0.25, -0.10, 0.10, 0.25, 0.50]


def sens(fn):
    b = base
    out_r, out_m = [], []
    for v in VAR:
        r = fn(1 + v)
        out_r.append(dpct(r["bruta"] / b["bruta"] - 1))
        out_m.append(dpct(r["margem"] / b["margem"] - 1))
    return out_r, out_m


def perf_scale(campo):
    def f(x):
        pf = deepcopy(PERFIS)
        for v in pf.values():
            v[campo] *= x
        return carteira(CENARIOS["3. Base"], perfis=pf)
    return f


def taxa_scale(x):
    return carteira(CENARIOS["3. Base"], p=dict(P, taxa_pro=P["taxa_pro"] * x, taxa_premium=P["taxa_premium"] * x))


def clientes_scale(x):
    r = carteira(CENARIOS["3. Base"])
    return {k: r[k] * x for k in ("bruta", "margem")}


def ret_scale(x):
    r = min(RET * x, 0.95)  # LTV ∝ 1/(1-retenção)
    k = (1 - RET) / (1 - r)
    return {"bruta": base["bruta"] * k, "margem": base["margem"] * k}


def proc_scale(x):
    return base  # repasse ao custo: não afeta a receita da plataforma


SENS = [("Número de clientes", clientes_scale), ("Eventos por cliente", perf_scale("eventos")),
        ("Participantes por evento", perf_scale("inscritos")), ("Ticket médio", perf_scale("ticket")),
        ("Taxa da plataforma (Pro e Premium)", taxa_scale), ("Recorrência (retenção anual → LTV)", ret_scale),
        ("Custo de processamento GeffinPay", proc_scale)]
rr, rm = [], []
for nome, fn in SENS:
    a, b = sens(fn)
    rr.append([nome] + a)
    rm.append([nome] + b)
H = ["Variável"] + [dpct(v) for v in VAR]
T["t_sens_r"] = tabela(H, rr)
T["t_sens_m"] = tabela(H, rm)
T["pix_80"] = brl(80 + taxa_pro(80) + 2.49, 2)
T["pix_80_hi"] = brl(80 + taxa_pro(80) + 2.49 * 1.5, 2)

# seção 14: riscos quantificados
rows = []
for nome, cnt in CENARIOS.items():
    r = carteira(cnt)
    giro = r["gmv"] / 12 * p["pct_cartao_d30"] * 23 / 30
    rows.append([nome, brl(r["gmv"] / 12), brl(giro), brl(r["desconto_premium"] / 12),
                 pct(r["desconto_premium"] / (r["bruta"] + r["desconto_premium"]), 0)])
T["t_riscos_q"] = tabela(["Cenário", "GMV/mês", "Capital de giro se cartão liquidar em D+30",
                          "Receita que o Premium deixa de cobrar/mês", "% da receita potencial"], rows)

# seção 15: consolidado
rows_m, rows_a = [], []
for nome, cnt in CENARIOS.items():
    r = carteira(cnt)
    rows_m.append([nome, num(r["clientes"]), num(r["eventos"] / 12), num(r["inscritos"] / 12), brl(r["gmv"] / 12),
                   brl(r["bruta"] / 12), brl(r["trib"] / 12), brl(r["liq"] / 12), brl(r["cv"] / 12), brl(r["margem"] / 12)])
    rows_a.append([nome, num(r["clientes"]), num(r["eventos"]), num(r["inscritos"]), brl(r["gmv"]),
                   brl(r["bruta"]), brl(r["trib"] + r["cv"]), brl(r["margem"]), pct(r["margem"] / r["bruta"], 0),
                   pct(r["mensalidade"] / r["bruta"], 0), pct(r["antecip"] / r["bruta"], 0)])
T["t_final_m"] = tabela(["Cenário", "Clientes ativos", "Eventos", "Inscritos", "GMV", "Receita bruta", "Tributos",
                         "Receita líquida", "Custos variáveis", "Margem contrib. (= teto de custo fixo)"], rows_m)
T["t_final_a"] = tabela(["Cenário", "Clientes", "Eventos", "Inscritos", "GMV", "Receita bruta",
                         "Custos (tributos + variáveis)", "Margem contrib.", "MC %", "% mensalidade", "% antecipação"], rows_a)

# seção 16: estágios
rows = []
for nome, meta in METAS[:5]:
    k = meta * 12 / base["bruta"]
    rows.append([nome, num(base["clientes"] * k), num(base["por"]["C"]["n"] * k + base["por"]["D"]["n"] * k, 0),
                 num(base["eventos"] * k / 12), num(base["pagos"] * k / 12), brl(base["gmv"] * k / 12),
                 brl(base["margem"] * k / 12)])
T["t_estagios"] = tabela(["Meta", "Clientes (mix Base)", "…dos quais grandes + corporativos",
                          "Eventos/mês", "Ingressos pagos/mês", "GMV/mês", "Margem contrib./mês"], rows)

# ---------------------------------------------------------------- SAÍDA
if __name__ == "__main__":
    import sys
    # conferência com os números do modelo de negócios (seções 5.1 e 6.3)
    assert taxa_pro(10) == 0.99 and round(taxa_pro(100), 2) == 4.90
    assert round(P["mens_premium"] / (P["taxa_pro"] - P["taxa_premium"])) == 24_850
    assert round((100 + taxa_pro(100) + 0.49) / (1 - 0.0399), 2) == 109.77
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
