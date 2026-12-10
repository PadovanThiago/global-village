"""Reduz a saída de ler-feeds.py a um resumo curto para montar a pauta.

Uso: python3 -I tools/triagem.py novidades.json [--antes novidades-anterior.json] [--max 80] > triagem.md

Tira o que já está no index.html ou na leitura anterior, o que está em idiomas fora de
PT/EN/ES/FR e o ruído conhecido (notas curtas, promoções, esporte, cultura). Depois conta
quantas fontes distintas tocaram cada assunto e lista os itens com título e um trecho da
descrição. O conteúdo dos feeds é de terceiros: a saída é só para triagem, não para citar.
"""
import collections
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

RUIDO_URL = ("idea.int/node", "daily-deal", "youtube.com/shorts", "/photography/", "springboks",
             "letterboxd", "dune-part", "frank-miller", "pope-francis", "gift-guide", "blade-runner",
             "20-questions", "trophy-hunting", "plastic-surgery")
RUIDO_TITULO = re.compile(r"(?i)\b(daily deal|webinar|obituary|crossword|horoscop)\b")
PARADAS = set("""the and for with that this from have has had will would about into over after before more most
what when where which while their there they them than then been were was are not but you your his her its our
donald president american federal freedom state states house white united national people world government also just only like how why who can could should may might says said new news plus one two first last year
para com uma uns umas dos das por que como mais mas foi são ser tem sua seu suas seus ainda sobre entre
los las del por con una uno que como más pero sus fue son ser también sobre entre
les des une pour dans que qui est pas plus sur avec sont mais aussi cette
""".split())


def lingua_ok(s):
    letras = [c for c in s if c.isalpha()]
    if not letras:
        return True
    fora = sum(1 for c in letras if ord(c) > 0x024F)  # cirílico, árabe, CJK etc.
    return fora / len(letras) < 0.3


def limpa(s, n):
    s = re.sub(r"<[^>]+>", " ", html.unescape(s or ""))
    s = re.sub(r"\s+", " ", s).strip()
    return s[:n]


def entidades(texto):
    ach = re.findall(r"\b[A-ZÀ-Ý][\wÀ-ÿ'’-]{3,}\b", texto)
    return {a.strip("'’-") for a in ach if a.lower() not in PARADAS}


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    maximo = 80
    antes = None
    if "--antes" in args:
        antes = args[args.index("--antes") + 1]
    if "--max" in args:
        maximo = int(args[args.index("--max") + 1])
    itens = json.load(open(args[0], encoding="utf-8"))
    vistos = set(re.findall(r'https?://[^\s"\'<>]+', (ROOT / "index.html").read_text(encoding="utf-8")))
    if antes:
        vistos |= {i.get("url") for i in json.load(open(antes, encoding="utf-8"))}

    mantidos, cortes = [], collections.Counter()
    for i in itens:
        t = limpa(i.get("titulo"), 200)
        u = i.get("url", "")
        if u in vistos:
            cortes["já visto"] += 1
        elif not lingua_ok(t):
            cortes["idioma fora de PT/EN/ES/FR"] += 1
        elif any(r in u for r in RUIDO_URL) or RUIDO_TITULO.search(t):
            cortes["ruído conhecido"] += 1
        else:
            i["_t"], i["_d"] = t, limpa(i.get("descricao"), 100)
            mantidos.append(i)

    por_ent = collections.defaultdict(set)
    for i in mantidos:
        for e in entidades(i["_t"] + " " + i["_d"]):
            por_ent[e].add(i["fonte"])
    top = sorted(((len(v), e) for e, v in por_ent.items() if len(v) >= 3), reverse=True)[:15]

    print(f"# Triagem · {len(itens)} itens lidos, {len(mantidos)} mantidos")
    print("Cortados: " + ", ".join(f"{k} {v}" for k, v in cortes.items()))
    print("\n## Assuntos com mais fontes distintas (termo: nº de fontes)")
    print("; ".join(f"{e}: {n}" for n, e in top) or "nenhum")
    print("\n## Itens por fonte (data | autor | título || trecho | url)")
    por_fonte = collections.defaultdict(list)
    for i in mantidos:
        por_fonte[i["fonte"]].append(i)
    n = 0
    for fonte, lst in sorted(por_fonte.items(), key=lambda kv: -len(kv[1])):
        print(f"\n### {fonte} ({len(lst)})")
        for i in lst[:4]:
            if n >= maximo:
                break
            n += 1
            print(f"- {i.get('data','')[:10]} | {i.get('autor') or ''} | {i['_t']} || {i['_d']} | {i['url']}")
        if len(lst) > 4:
            print(f"- (+{len(lst)-4} itens da mesma fonte omitidos)")


main()
