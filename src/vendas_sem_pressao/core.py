"""Núcleo do ARA 172 — Vendas sem Pressão.

Classifica objeções, avalia respostas consultivas (escuta, valor,
ausência de pressão e próximo passo) e lê um funil ético (conversões
e insistência por pessoa). Só stdlib, offline, determinístico.
"""

CATEGORIAS = {
    "preço": ["caro", "preço", "desconto", "custa", "orçamento", "barato"],
    "tempo": ["tempo", "agora não", "depois", "ocupado", "momento", "pressa"],
    "confiança": ["confiança", "garantia", "risco", "e se não", "certeza", "funciona mesmo"],
    "concorrência": ["concorrente", "outra empresa", "já uso", "já tenho", "fornecedor atual"],
    "necessidade": ["não preciso", "não vejo necessidade", "já resolvo", "não é prioridade"],
    "autoridade": ["falar com", "meu chefe", "sócio", "aprovação", "decidir sozinho"],
}

ESCUTA = ["entendo", "faz sentido", "me conta", "o que", "como você", "qual", "posso perguntar"]
VALOR = ["resultado", "economia", "tempo que", "resolve", "benefício", "retorno", "evita", "ganha"]
PRESSAO = ["só hoje", "última chance", "vai perder", "agora ou nunca", "promoção relâmpago",
           "todo mundo já", "se não fechar", "preço sobe amanhã"]
PROXIMO_PASSO = ["posso te mostrar", "agendar", "testar", "demonstração", "próximo passo",
                 "te mando", "conversar na", "15 minutos"]


def classificar_objecao(texto):
    t = (texto or "").lower()
    melhor, pontos = "geral", 0
    for categoria, palavras in CATEGORIAS.items():
        p = sum(1 for palavra in palavras if palavra in t)
        if p > pontos:
            melhor, pontos = categoria, p
    return melhor


def avaliar_resposta(objecao, resposta):
    r = (resposta or "").lower()
    alertas, dicas = [], []
    escuta = min(30, 12 * sum(1 for p in ESCUTA if p in r) + (10 if "?" in r else 0))
    valor = min(30, 12 * sum(1 for p in VALOR if p in r))
    proximo = 20 if any(p in r for p in PROXIMO_PASSO) else 0
    etica = 20
    for p in PRESSAO:
        if p in r:
            etica -= 10
            alertas.append(f'pressão detectada: "{p}" — urgência inventada quebra confiança')
    etica = max(0, etica)
    if escuta < 15:
        dicas.append("comece escutando: valide a objeção e faça uma pergunta aberta")
    if valor < 15:
        dicas.append("conecte com o resultado que o cliente busca, não com a lista de recursos")
    if proximo == 0:
        dicas.append("feche com um próximo passo pequeno e sem compromisso (ex.: testar por 7 dias)")
    if not dicas:
        dicas.append("resposta consultiva completa: escuta, valor e próximo passo sem pressão")
    nota = escuta + valor + proximo + etica
    nivel = ("exemplar" if nota >= 85 else "consultiva" if nota >= 65
             else "em construção" if nota >= 40 else "empurrando a venda")
    return {
        "objecao": objecao,
        "categoria": classificar_objecao(objecao),
        "nota": nota,
        "nivel": nivel,
        "componentes": {"escuta": escuta, "valor": valor, "etica": etica, "proximo_passo": proximo},
        "alertas": alertas,
        "dicas": dicas,
    }


def analisar_funil(etapas):
    """etapas: [{etapa, pessoas, toques}] na ordem do funil."""
    saida, alertas = [], []
    anterior = None
    for e in etapas or []:
        pessoas = int(e.get("pessoas", 0))
        toques = int(e.get("toques", 0))
        if pessoas < 0 or toques < 0:
            raise ValueError("pessoas e toques não podem ser negativos")
        conversao = None
        if anterior:
            conversao = round(pessoas * 100 / anterior)
            if pessoas > anterior:
                alertas.append(f'"{e.get("etapa")}" tem mais pessoas que a etapa anterior — confira os números')
        insistencia = round(toques / pessoas, 1) if pessoas else 0
        if insistencia > 3:
            alertas.append(
                f'"{e.get("etapa")}": {insistencia} toques por pessoa — insistência vira pressão; '
                "espaçe e ofereça uma saída fácil")
        saida.append({"etapa": e.get("etapa", ""), "pessoas": pessoas, "toques": toques,
                      "conversao_da_anterior": conversao, "toques_por_pessoa": insistencia})
        anterior = pessoas
    return {"etapas": saida, "alertas": alertas}


def analisar(entrada):
    if not isinstance(entrada, dict):
        raise ValueError("entrada deve ser um objeto JSON")
    respostas = [avaliar_resposta(r.get("objecao", ""), r.get("resposta", ""))
                 for r in entrada.get("respostas", [])]
    funil = analisar_funil(entrada.get("funil", []))
    nota_media = round(sum(r["nota"] for r in respostas) / len(respostas)) if respostas else 0
    return {
        "respostas": respostas,
        "nota_media": nota_media,
        "funil": funil,
        "resumo": (f"{len(respostas)} resposta(s) avaliadas, média {nota_media}/100 · "
                   f"{len(funil['alertas'])} alerta(s) de funil"),
    }


def entrada_demo():
    return {
        "respostas": [
            {"objecao": "Achei caro, está fora do orçamento",
             "resposta": "Entendo, faz sentido olhar o preço com calma. Posso perguntar: "
                         "o que pesa mais, o valor total ou o retorno? Quem usa economiza "
                         "cerca de 5 horas por semana. Posso te mostrar os números em 15 minutos, sem compromisso?"},
            {"objecao": "Agora não tenho tempo para isso",
             "resposta": "Só hoje consigo esse desconto, é a última chance, se não fechar vai perder!"},
            {"objecao": "Já uso o fornecedor atual e funciona",
             "resposta": "Faz sentido manter o que funciona. O que você mais valoriza nele hoje? "
                         "Se um dia quiser comparar o resultado lado a lado, posso te mandar um teste gratuito."},
            {"objecao": "E se não funcionar para a minha equipe?",
             "resposta": "Boa pergunta — esse risco é real. Por isso o próximo passo é testar "
                         "com duas pessoas por 7 dias e medir o resultado antes de decidir qualquer coisa."},
        ],
        "funil": [
            {"etapa": "conversas", "pessoas": 40, "toques": 40},
            {"etapa": "demonstrações", "pessoas": 22, "toques": 30},
            {"etapa": "testes", "pessoas": 12, "toques": 18},
            {"etapa": "clientes", "pessoas": 7, "toques": 8},
        ],
    }


def demo():
    return analisar(entrada_demo())


def relatorio_demo():
    r = demo()
    linhas = ["ARA 172 — Vendas sem Pressão · demo offline (referência 2026-12-16, dados fictícios)"]
    for resp in r["respostas"]:
        linhas.append(f'Objeção ({resp["categoria"]}): "{resp["objecao"]}" → {resp["nota"]}/100 ({resp["nivel"]})')
        for a in resp["alertas"]:
            linhas.append(f"  ⚠ {a}")
    for e in r["funil"]["etapas"]:
        conv = f' · conversão {e["conversao_da_anterior"]}%' if e["conversao_da_anterior"] is not None else ""
        linhas.append(f'Funil ético · {e["etapa"]}: {e["pessoas"]} pessoas{conv} · {e["toques_por_pessoa"]} toques/pessoa')
    linhas.append(f'Nota média das respostas: {r["nota_media"]}/100')
    return "\n".join(linhas) + "\n"


def grafico_svg():
    r = demo()
    barras = [(f'Objeção de {x["categoria"]}', x["nota"]) for x in r["respostas"]]
    barras.append(("Nota média", r["nota_media"]))
    s = ['<svg xmlns="http://www.w3.org/2000/svg" width="760" height="400" viewBox="0 0 760 400">',
         '<rect width="760" height="400" rx="24" fill="#170e02"/>',
         '<text x="36" y="52" font-family="sans-serif" font-size="26" font-weight="bold" fill="#fef3c7">ARA 172 · Vendas sem Pressão</text>',
         '<text x="36" y="80" font-family="sans-serif" font-size="15" fill="#fbbf24">nota das respostas às objeções da demo (0–100)</text>']
    for i, (rotulo, valor) in enumerate(barras):
        y = 112 + i * 54
        cor = "#f59e0b" if i < len(barras) - 1 else "#fde68a"
        s.append(f'<text x="36" y="{y + 20}" font-family="sans-serif" font-size="16" fill="#fde68a">{rotulo}</text>')
        s.append(f'<rect x="260" y="{y}" width="400" height="26" rx="13" fill="#2b1d05"/>')
        s.append(f'<rect x="260" y="{y}" width="{valor * 4}" height="26" rx="13" fill="{cor}"/>')
        s.append(f'<text x="676" y="{y + 21}" font-family="sans-serif" font-size="20" font-weight="bold" fill="#fffbeb">{valor}</text>')
    s.append("</svg>")
    return "\n".join(s) + "\n"
