"""Gera o arquivo de impressão do Baralho do Villa.

Uso:  python3 -I brand/villa/baralho/gerar_baralho.py

Escreve baralho.html ao lado deste arquivo e, se o Google Chrome estiver
instalado, imprime baralho-villa-impressao.pdf (56 páginas de 69,5 × 94,9 mm,
formato pôquer com 3 mm de sangria) e prancha.png com todas as cartas.

As coordenadas seguem o componente Carta do Villa: viewBox de 695 × 949
unidades (10 unidades por milímetro), corte em 0..635 × 0..889.
"""

import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.relpath(os.path.join(AQUI, "..", "..", "..", "fonts"), AQUI)

PAPEL = "#F3EBDD"
TINTA = "#1E1A16"
TINTA_SUAVE = "#5E5547"
LINHA = "#CDBFA6"
OCRE = "#C19440"
VERDE = "#415E3A"
VERDE_TRELICA = "#52714A"
VERMELHO = "#A33A2A"
VIOLETA = "#55478A"

# Desenhos na grade de 48 (os mesmos de brand/villa/naipes).
NAIPE_SVG = {
    "arvore": '<circle cx="11" cy="17" r="7.5"/><circle cx="19" cy="10" r="8.5"/><circle cx="29" cy="9.5" r="8.5"/><circle cx="37" cy="16.5" r="7.5"/><circle cx="24" cy="18" r="8"/><polygon points="22,26 26,26 27.5,46 20.5,46"/><polygon points="22.6,36.5 25.2,35 14.5,21.5 12,23"/><polygon points="25.4,36.5 22.8,35 33.5,21.5 36,23"/>',
    "roda": '<path fill-rule="evenodd" d="M24 3a21 21 0 1 0 0.001 0Z M24 9a15 15 0 1 1 -0.001 0Z"/><circle cx="24" cy="24" r="5"/>'
    + "".join(f'<rect x="22.4" y="8" width="3.2" height="16" transform="rotate({a} 24 24)"/>' for a in range(0, 360, 45)),
    "estrela": '<polygon points="24.00,2.00 26.37,18.27 32.49,15.51 29.73,21.63 46.00,24.00 29.73,26.37 32.49,32.49 26.37,29.73 24.00,46.00 21.63,29.73 15.51,32.49 18.27,26.37 2.00,24.00 18.27,21.63 15.51,15.51 21.63,18.27"/>',
    "chama": '<path fill-rule="evenodd" d="M24 2 C27 10 37 16 37 29 C37 39 31 46 24 46 C17 46 11 39 11 29 C11 22 15 17 17 12 C19 18 21 20 23 21 C21 14 21 8 24 2 Z M24 30 C26.5 33 29 35.5 29 39 C29 42 26.8 44 24 44 C21.2 44 19 42 19 39 C19 35.5 21.5 33 24 30 Z"/>',
}

# Monograma do Villa: o A com o plátano (grade 0..88 × 0..100).
MONOGRAMA = '<polygon points="35,0 53,0 88,100 70,100 44,24 18,100 0,100"/><circle cx="44" cy="63" r="6"/><circle cx="37.5" cy="68.5" r="5"/><circle cx="50.5" cy="68.5" r="5"/><circle cx="44" cy="70" r="5"/><polygon points="42.5,76 45.5,76 46.8,100 41.2,100"/><polygon points="43.2,86 44.8,87.6 37.6,73.6 36,74.6"/><polygon points="44.8,86 43.2,87.6 50.4,73.6 52,74.6"/>'
WORDMARK = '<polygon points="0,0 18,0 44,76 70,0 88,0 53,100 35,100"/><rect x="98" y="0" width="17" height="100"/><polygon points="132,0 149,0 149,83 190,83 190,100 132,100"/><polygon points="204,0 221,0 221,83 262,83 262,100 204,100"/><polygon points="309,0 327,0 362,100 344,100 318,24 292,100 274,100"/><circle cx="318" cy="63" r="6"/><circle cx="311.5" cy="68.5" r="5"/><circle cx="324.5" cy="68.5" r="5"/><circle cx="318" cy="70" r="5"/><polygon points="316.5,76 319.5,76 320.8,100 315.2,100"/><polygon points="317.2,86 318.8,87.6 311.6,73.6 310,74.6"/><polygon points="318.8,86 317.2,87.6 324.4,73.6 326,74.6"/>'

# Naipes na ordem do arquivo de impressão.
NAIPES = [
    {"id": "arvore", "nome": "Árvores", "de": "das Árvores", "sentido": "Conhecimento", "cor": TINTA, "em1941": "em 1941, fechadura · conhecimento"},
    {"id": "roda", "nome": "Rodas", "de": "das Rodas", "sentido": "Inovação", "cor": VERMELHO, "em1941": "em 1941, roda · revolução"},
    {"id": "estrela", "nome": "Estrelas", "de": "das Estrelas", "sentido": "Modo de vida", "cor": TINTA, "em1941": "em 1941, estrela · sonho"},
    {"id": "chama", "nome": "Chamas", "de": "das Chamas", "sentido": "Comunidade", "cor": VERMELHO, "em1941": "em 1941, chama · amor"},
]

# Elenco aprovado por Thiago Padovan e Nilton Lessa em 28.XI.2026.
FIGURAS = {
    "arvore": {
        "G": ("Baruch Spinoza", "a liberdade de filosofar"),
        "S": ("Anne Applebaum", "a memória contra a autocracia"),
        "M": ("Karl Popper", "erro e correção"),
    },
    "roda": {
        "G": ("Thomas Paine", "os direitos do homem"),
        "S": ("Jane Jacobs", "a economia das cidades"),
        "M": ("Amartya Sen", "liberdade como desenvolvimento"),
    },
    "estrela": {
        "G": ("John Stuart Mill", "experimentos de vida"),
        "S": ("Judith Shklar", "o liberalismo do medo"),
        "M": ("Timothy Snyder", "lições contra a tirania"),
    },
    "chama": {
        "G": ("Alexis de Tocqueville", "a arte de se associar"),
        "S": ("Hannah Arendt", "pluralidade"),
        "M": ("Francis Fukuyama", "a confiança"),
    },
}
PAPEL_CORTE = {"G": "Gênio", "S": "Sereia", "M": "Mago"}

TEXTO_ROSTO = (
    "Entre 1940 e 1941, na Villa Air-Bel, em Marselha, artistas e intelectuais "
    "perseguidos pelo nazismo esperaram a chance de deixar a França com a ajuda da "
    "rede de Varian Fry. Enquanto esperavam, os surrealistas da casa desenharam o "
    "Jogo de Marselha, em que o Gênio, a Sereia e o Mago tomaram o lugar do rei, da "
    "dama e do valete. Este baralho segue aquele e põe nas cartas de corte clássicos "
    "da democracia liberal. Em 1941 o Mago das Rodas era Pancho Villa, desenhado por "
    "Max Ernst, e a homenagem a ele fica nesta carta, com a nossa assinatura."
)

CX, CY = 317.5, 444.5


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def naipe(nid, x, y, escala, cor, rot=0):
    return (
        f'<g transform="translate({x} {y}) rotate({rot}) scale({escala / 48}) translate(-24 -24)" '
        f'fill="{cor}" color="{cor}">{NAIPE_SVG[nid]}</g>'
    )


def texto(x, y, t, familia, tam, peso=400, cor=TINTA, italico=False, espaco=0, ancora="middle"):
    estilo = "italic" if italico else "normal"
    return (
        f'<text x="{x}" y="{y}" font-family="{familia}" font-size="{tam}" font-weight="{peso}" '
        f'font-style="{estilo}" fill="{cor}" text-anchor="{ancora}" letter-spacing="{espaco}">{esc(t)}</text>'
    )


def moldura(fundo=PAPEL):
    return (
        f'<rect x="-30" y="-30" width="695" height="949" fill="{fundo}"/>'
        f'<rect x="22" y="22" width="591" height="845" fill="none" stroke="{LINHA}" stroke-width="2.2"/>'
    )


def indice(valor, n):
    um = texto(58, 92, valor, "Archivo", 58, 700, n["cor"]) + naipe(n["id"], 58, 138, 40, n["cor"])
    return um + f'<g transform="rotate(180 {CX} {CY})">{um}</g>'


def svg(corpo):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-30 -30 695 949">{corpo}</svg>'


# Disposição clássica de pips: (x, y). Os da metade de baixo ficam invertidos.
C1, C2, C3 = 187.5, 317.5, 447.5
Y = [164.5, 351.17, 537.83, 724.5]
PIPS = {
    2: [(C2, 164.5), (C2, 724.5)],
    3: [(C2, 164.5), (C2, 444.5), (C2, 724.5)],
    4: [(C1, 164.5), (C3, 164.5), (C1, 724.5), (C3, 724.5)],
    5: [(C1, 164.5), (C3, 164.5), (C2, 444.5), (C1, 724.5), (C3, 724.5)],
    6: [(c, y) for y in (164.5, 444.5, 724.5) for c in (C1, C3)],
    7: [(c, y) for y in (164.5, 444.5, 724.5) for c in (C1, C3)] + [(C2, 304.5)],
    8: [(c, y) for y in (164.5, 444.5, 724.5) for c in (C1, C3)] + [(C2, 304.5), (C2, 584.5)],
    9: [(c, y) for y in Y for c in (C1, C3)] + [(C2, 444.5)],
    10: [(c, y) for y in Y for c in (C1, C3)] + [(C2, 257.83), (C2, 631.17)],
}


def carta_numero(n, v):
    corpo = moldura() + indice(str(v), n)
    for x, y in PIPS[v]:
        corpo += naipe(n["id"], x, y, 92, n["cor"], 180 if y > CY else 0)
    return svg(corpo)


def carta_as(n):
    corpo = moldura() + indice("A", n)
    corpo += naipe(n["id"], CX, 394.5, 250, n["cor"])
    corpo += texto(CX, 614.5, n["nome"].upper(), "Archivo", 34, 700, n["cor"], espaco=6)
    corpo += texto(CX, 664.5, n["sentido"], "Newsreader", 36, 400, TINTA_SUAVE, italico=True)
    corpo += texto(CX, 742, n["em1941"], "Courier Prime", 22, 400, VIOLETA, espaco=1)
    return svg(corpo)


def quebra(t, limite):
    """Quebra t em linhas de até `limite` caracteres, sem cortar palavras."""
    linhas, atual = [], ""
    for p in t.split():
        if atual and len(atual) + 1 + len(p) > limite:
            linhas.append(atual)
            atual = p
        else:
            atual = f"{atual} {p}".strip()
    linhas.append(atual)
    return linhas


def nome_em_linhas(nome):
    if len(nome) <= 12:
        return [nome]
    partes = nome.split()
    # Divide no espaço que deixa as linhas mais equilibradas.
    melhor = min(range(1, len(partes)), key=lambda i: abs(len(" ".join(partes[:i])) - len(" ".join(partes[i:]))))
    return [" ".join(partes[:melhor]), " ".join(partes[melhor:])]


def carta_corte(n, valor):
    nome, epiteto = FIGURAS[n["id"]][valor]
    metade = texto(CX, 150, f'{PAPEL_CORTE[valor]} {n["de"]}'.upper(), "Archivo", 22, 700, n["cor"], espaco=4)
    linhas = nome_em_linhas(nome)
    y = 205 if len(linhas) == 2 else 222
    for linha in linhas:
        metade += texto(CX, y, linha, "Newsreader", 62, 500, TINTA)
        y += 64
    y += -2
    for linha in quebra(epiteto, 32):
        metade += texto(CX, y, linha, "Newsreader", 30, 400, TINTA_SUAVE, italico=True)
        y += 34
    corpo = moldura() + indice(valor, n) + metade + f'<g transform="rotate(180 {CX} {CY})">{metade}</g>'
    corpo += f'<line x1="70" y1="{CY}" x2="247.5" y2="{CY}" stroke="{n["cor"]}" stroke-width="3"/>'
    corpo += f'<line x1="387.5" y1="{CY}" x2="565" y2="{CY}" stroke="{n["cor"]}" stroke-width="3"/>'
    corpo += f'<circle cx="{CX}" cy="{CY}" r="54" fill="{OCRE}"/>'
    corpo += naipe(n["id"], CX, CY, 62, TINTA)
    return svg(corpo)


def carta_curinga(fundo, faixas, texto_cor, uid):
    corpo = f'<rect x="-30" y="-30" width="695" height="949" fill="{fundo}"/>'
    altura = (769 - 120) / 3
    for i, (nid, cor) in enumerate(faixas):
        y0 = 120 + i * altura
        corpo += f'<clipPath id="{uid}-{i}"><rect x="60" y="{y0}" width="515" height="{altura}"/></clipPath>'
        corpo += f'<g clip-path="url(#{uid}-{i})">{naipe(nid, CX, 258.17 + i * 186.33, 260, cor)}</g>'
        if i:
            corpo += f'<line x1="60" y1="{y0}" x2="575" y2="{y0}" stroke="{texto_cor}" stroke-width="2" stroke-dasharray="10 8"/>'
    corpo += texto(CX, 92, "CURINGA", "Archivo", 30, 700, texto_cor, espaco=10)
    corpo += texto(CX, 827, "jogo de domingo", "Courier Prime", 22, 400, texto_cor, espaco=1)
    return svg(corpo)


def carta_verso():
    corpo = f'<rect x="-30" y="-30" width="695" height="949" fill="{VERDE}"/>'
    corpo += '<clipPath id="verso-dentro"><rect x="40" y="40" width="555" height="809"/></clipPath><g clip-path="url(#verso-dentro)">'
    for linha, y in enumerate(range(-20, 909, 58)):
        x0 = -31 if linha % 2 == 0 else -2
        for col, x in enumerate(range(x0, 700, 58)):
            nid = ("estrela", "arvore")[(col + linha) % 2]
            corpo += naipe(nid, x, y, 20, VERDE_TRELICA, 180 if y > CY else 0)
    corpo += "</g>"
    corpo += f'<rect x="40" y="40" width="555" height="809" fill="none" stroke="{OCRE}" stroke-width="3"/>'
    corpo += f'<rect x="54" y="54" width="527" height="781" fill="none" stroke="{OCRE}" stroke-width="1.2"/>'
    corpo += f'<circle cx="{CX}" cy="{CY}" r="122" fill="{VERDE}" stroke="{OCRE}" stroke-width="3"/>'
    corpo += f'<g transform="translate(251.5 369.5) scale(1.5)" fill="{PAPEL}">{MONOGRAMA}</g>'
    return svg(corpo)


def carta_rosto():
    corpo = moldura()
    corpo += f'<g transform="translate(167.5 62) scale(0.8287)" fill="{TINTA}">{WORDMARK}</g>'
    corpo += texto(CX, 186, "Baralho do Villa", "Newsreader", 34, 400, TINTA, italico=True)
    corpo += (
        '<foreignObject x="62" y="214" width="511" height="380">'
        '<div xmlns="http://www.w3.org/1999/xhtml" style="font:400 21.5px/28.5px Newsreader;'
        f'color:{TINTA};text-align:left;hyphens:auto" lang="pt-BR">{esc(TEXTO_ROSTO)}</div></foreignObject>'
    )
    y = 628
    for n in NAIPES:
        corpo += naipe(n["id"], 84, y - 8, 26, n["cor"])
        corpo += texto(110, y, n["nome"], "Archivo", 20, 700, TINTA, ancora="start")
        corpo += texto(573, y, n["sentido"], "Newsreader", 21, 400, TINTA_SUAVE, italico=True, ancora="end")
        y += 40
    corpo += f'<line x1="62" y1="{y - 12}" x2="573" y2="{y - 12}" stroke="{LINHA}" stroke-width="1.5"/>'
    corpo += texto(CX, 812, "52 cartas · 2 curingas · edição de 2026", "Courier Prime", 18, 400, VIOLETA, espaco=1)
    corpo += texto(CX, 840, "VILLA · AIR-BEL · MCMXLI", "Courier Prime", 18, 700, VIOLETA, espaco=2)
    return svg(corpo)


def cartas():
    lista = [("rosto", carta_rosto())]
    for n in NAIPES:
        lista.append((f'{n["id"]}-A', carta_as(n)))
        for v in range(2, 11):
            lista.append((f'{n["id"]}-{v}', carta_numero(n, v)))
        for v in "GSM":
            lista.append((f'{n["id"]}-{v}', carta_corte(n, v)))
    lista.append(("curinga-ocre", carta_curinga(OCRE, [("estrela", TINTA), ("roda", VERMELHO), ("chama", PAPEL)], TINTA, "c1")))
    lista.append(("curinga-tinta", carta_curinga(TINTA, [("estrela", PAPEL), ("roda", OCRE), ("chama", VERMELHO)], PAPEL, "c2")))
    lista.append(("verso", carta_verso()))
    return lista


FONT_FACE = f"""
@font-face{{font-family:Archivo;src:url("{FONTES}/Archivo-Variable.woff2");font-weight:100 900}}
@font-face{{font-family:Newsreader;src:url("{FONTES}/Newsreader-Variable.woff2");font-weight:200 800}}
@font-face{{font-family:Newsreader;src:url("{FONTES}/Newsreader-Italic-Variable.woff2");font-weight:200 800;font-style:italic}}
@font-face{{font-family:"Courier Prime";src:url("{FONTES}/CourierPrime-Regular.woff2");font-weight:400}}
@font-face{{font-family:"Courier Prime";src:url("{FONTES}/CourierPrime-Bold.woff2");font-weight:700}}
"""


def main():
    lista = cartas()
    assert len(lista) == 56, len(lista)
    impressao = (
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Baralho do Villa</title><style>'
        + FONT_FACE
        + "@page{size:69.5mm 94.9mm;margin:0}html,body{margin:0;padding:0}"
        ".pg{width:69.5mm;height:94.9mm;page-break-after:always;break-after:page;overflow:hidden}"
        ".pg svg{display:block;width:69.5mm;height:94.9mm}</style></head><body>"
        + "".join(f'<div class="pg" id="{cid}">{s}</div>' for cid, s in lista)
        + "</body></html>"
    )
    prancha = (
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>'
        + FONT_FACE
        + "html,body{margin:0;background:#8A8174}body{display:grid;grid-template-columns:repeat(14,139px);gap:6px;padding:6px;width:2028px}"
        "svg{display:block;width:139px;height:190px}</style></head><body>"
        + "".join(s for _, s in lista)
        + "</body></html>"
    )
    with open(os.path.join(AQUI, "baralho.html"), "w") as f:
        f.write(impressao)
    with open(os.path.join(AQUI, "prancha.html"), "w") as f:
        f.write(prancha)

    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if not os.path.exists(chrome):
        print("Chrome não encontrado; abra baralho.html e imprima em PDF.")
        return
    base = ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", "--virtual-time-budget=4000"]
    subprocess.run([chrome, *base, "--no-pdf-header-footer", f"--print-to-pdf={os.path.join(AQUI, 'baralho-villa-impressao.pdf')}",
                    "file://" + os.path.join(AQUI, "baralho.html")], check=True, stderr=subprocess.DEVNULL)
    subprocess.run([chrome, *base, "--window-size=2040,812", f"--screenshot={os.path.join(AQUI, 'prancha.png')}",
                    "file://" + os.path.join(AQUI, "prancha.html")], check=True, stderr=subprocess.DEVNULL)
    os.remove(os.path.join(AQUI, "prancha.html"))
    print("ok: baralho-villa-impressao.pdf e prancha.png")


if __name__ == "__main__":
    sys.exit(main())
