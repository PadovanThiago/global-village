"""Gera o kit de identidade visual do Villa e do Global Village para as redes sociais.

Uso:  python3 -I brand/kit-redes/gerar_kit.py

Escreve as imagens em brand/kit-redes/saida/ e empacota tudo em
brand/kit-redes/kit-identidade-villa-global-village.zip. Precisa do Google Chrome.
Tudo sai do sistema visual do Villa (brand/villa/), aprovado na rodada 2 de 28.XI.2026.
"""

import os
import shutil
import subprocess
import tempfile
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", ".."))
SAIDA = os.path.join(AQUI, "saida")
ZIP = os.path.join(AQUI, "kit-identidade-villa-global-village.zip")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

PAPEL, PAPEL2, TINTA, SUAVE, LINHA = "#F3EBDD", "#E8DCC6", "#1E1A16", "#5E5547", "#CDBFA6"
OCRE, VERDE, VERMELHO, VIOLETA, OCRE_TEXTO = "#C19440", "#415E3A", "#A33A2A", "#55478A", "#7A5718"

MONO = '<polygon points="35,0 53,0 88,100 70,100 44,24 18,100 0,100"/><circle cx="44" cy="63" r="6"/><circle cx="37.5" cy="68.5" r="5"/><circle cx="50.5" cy="68.5" r="5"/><circle cx="44" cy="70" r="5"/><polygon points="42.5,76 45.5,76 46.8,100 41.2,100"/><polygon points="43.2,86 44.8,87.6 37.6,73.6 36,74.6"/><polygon points="44.8,86 43.2,87.6 50.4,73.6 52,74.6"/>'
WORD = '<polygon points="0,0 18,0 44,76 70,0 88,0 53,100 35,100"/><rect x="98" y="0" width="17" height="100"/><polygon points="132,0 149,0 149,83 190,83 190,100 132,100"/><polygon points="204,0 221,0 221,83 262,83 262,100 204,100"/><polygon points="309,0 327,0 362,100 344,100 318,24 292,100 274,100"/><circle cx="318" cy="63" r="6"/><circle cx="311.5" cy="68.5" r="5"/><circle cx="324.5" cy="68.5" r="5"/><circle cx="318" cy="70" r="5"/><polygon points="316.5,76 319.5,76 320.8,100 315.2,100"/><polygon points="317.2,86 318.8,87.6 311.6,73.6 310,74.6"/><polygon points="318.8,86 317.2,87.6 324.4,73.6 326,74.6"/>'
NAIPES = {
    "arvores": ('<circle cx="11" cy="17" r="7.5"/><circle cx="19" cy="10" r="8.5"/><circle cx="29" cy="9.5" r="8.5"/><circle cx="37" cy="16.5" r="7.5"/><circle cx="24" cy="18" r="8"/><polygon points="22,26 26,26 27.5,46 20.5,46"/><polygon points="22.6,36.5 25.2,35 14.5,21.5 12,23"/><polygon points="25.4,36.5 22.8,35 33.5,21.5 36,23"/>', TINTA, "Conhecimento"),
    "rodas": ('<path fill-rule="evenodd" d="M24 3a21 21 0 1 0 0.001 0Z M24 9a15 15 0 1 1 -0.001 0Z"/><circle cx="24" cy="24" r="5"/>' + "".join(f'<rect x="22.4" y="8" width="3.2" height="16" transform="rotate({a} 24 24)"/>' for a in range(0, 360, 45)), VERMELHO, "Inovação"),
    "estrelas": ('<polygon points="24.00,2.00 26.37,18.27 32.49,15.51 29.73,21.63 46.00,24.00 29.73,26.37 32.49,32.49 26.37,29.73 24.00,46.00 21.63,29.73 15.51,32.49 18.27,26.37 2.00,24.00 18.27,21.63 15.51,15.51 21.63,18.27"/>', TINTA, "Modo de vida"),
    "chamas": ('<path fill-rule="evenodd" d="M24 2 C27 10 37 16 37 29 C37 39 31 46 24 46 C17 46 11 39 11 29 C11 22 15 17 17 12 C19 18 21 20 23 21 C21 14 21 8 24 2 Z M24 30 C26.5 33 29 35.5 29 39 C29 42 26.8 44 24 44 C21.2 44 19 42 19 39 C19 35.5 21.5 33 24 30 Z"/>', VERMELHO, "Comunidade"),
}

FONTES = os.path.join(RAIZ, "fonts")
CSS = f"""
@font-face{{font-family:Newsreader;src:url("file://{FONTES}/Newsreader-Variable.woff2");font-weight:200 800}}
@font-face{{font-family:Newsreader;src:url("file://{FONTES}/Newsreader-Italic-Variable.woff2");font-weight:200 800;font-style:italic}}
@font-face{{font-family:Archivo;src:url("file://{FONTES}/Archivo-Variable.woff2");font-weight:100 900}}
@font-face{{font-family:"Courier Prime";src:url("file://{FONTES}/CourierPrime-Bold.woff2");font-weight:700}}
html,body{{margin:0;padding:0;overflow:hidden}}
"""

MARCAS = {
    "villa": {"nome": "Villa", "tagline": {"pt": "Think tank pela democracia liberal"}},
    "global-village": {
        "nome": "Global Village",
        "tagline": {
            "pt": "Uma rede internacional para entender e fortalecer a democracia liberal",
            "en": "An international network to understand and strengthen liberal democracy",
        },
    },
}


def pagina(w, h, corpo, fundo):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}html,body{{width:{w}px;height:{h}px;background:{fundo}}}</style></head><body>{corpo}</body></html>'


def render(html, destino, w, h, transparente=False, escala=1):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(html)
        tmp = f.name
    args = [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
            "--virtual-time-budget=3000", f"--window-size={w},{h}", f"--force-device-scale-factor={escala}",
            f"--screenshot={destino}"]
    if transparente:
        args.append("--default-background-color=00000000")
    subprocess.run(args + ["file://" + tmp], check=True, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    os.remove(tmp)


def mono_svg(cor, altura, estilo=""):
    return f'<svg viewBox="-6 -6 100 112" style="height:{altura}px;width:{altura * 100 / 112}px;display:block;flex:none;{estilo}"><g fill="{cor}">{MONO}</g></svg>'


def word_svg(cor, altura):
    return f'<svg viewBox="0 0 362 100" style="height:{altura}px;width:{altura * 3.62}px;display:block;flex:none"><g fill="{cor}">{WORD}</g></svg>'


def gv_lockup(cor, altura_nome):
    return (f'<div style="display:flex;align-items:center;gap:{altura_nome * .33}px;color:{cor}">'
            + mono_svg(cor, altura_nome * 1.22)
            + f'<span style="font:500 {altura_nome}px/1 Newsreader;font-variation-settings:\'opsz\' 72;letter-spacing:{-altura_nome * .022}px;white-space:nowrap">Global Village</span></div>')


def fachada(w, h, by, bh, linhas, direita=None):
    """A fachada de Air-Bel em blocos, presa à direita e sangrando em cima e embaixo.
    As janelas ficam dentro da faixa visível (by, bh). Devolve o SVG e onde a fachada começa."""
    passo = bh / linhas
    jh = passo * .46
    jw = jh * .667
    gx = jw * .92
    ocre = 3 * jw + 4 * gx
    limite = w * .3 / 1.5
    if ocre > limite:
        jw, gx = jw * limite / ocre, gx * limite / ocre
        jh = jw * 1.5
        ocre = limite
    lateral = ocre * .5
    x0 = (direita or w) - ocre - lateral
    s = f'<svg width="{w}" height="{h}" style="position:absolute;inset:0"><rect x="{x0}" y="0" width="{ocre}" height="{h}" fill="{OCRE}"/>'
    for r in range(linhas):
        y = by + passo * r + (passo - jh) / 2
        for c in range(3):
            s += f'<rect x="{x0 + gx + c * (jw + gx)}" y="{y}" width="{jw}" height="{jh}" fill="{VERDE}"/>'
    corte = by + bh * .6
    s += f'<rect x="{x0 + ocre}" y="0" width="{lateral}" height="{corte}" fill="{TINTA}"/>'
    s += f'<rect x="{x0 + ocre}" y="{corte}" width="{lateral}" height="{h - corte}" fill="{PAPEL2}"/>'
    s += f'<line x1="{x0 + ocre}" y1="{by + bh * .85}" x2="{x0 + ocre + lateral}" y2="{by + bh * .85}" stroke="{LINHA}" stroke-width="{max(1, bh / 300)}"/></svg>'
    return s, x0


def banner(marca, lingua, w, h, banda=None, linhas=2, esquerda=None, direita=None):
    by, bh = banda or (0, h)
    fs, x0 = fachada(w, h, by, bh, linhas, direita)
    esq = esquerda if esquerda is not None else max(bh * .14, w * .045)
    largura = x0 - esq - bh * .12
    tag = MARCAS[marca]["tagline"][lingua]
    if marca == "villa":
        logo = word_svg(TINTA, bh * .2)
    else:
        nome = min(bh * .22, largura / 7.4)
        logo = gv_lockup(TINTA, nome)
    tam = max(bh * .072, 13)
    txt = (f'<div style="position:absolute;left:{esq}px;top:{by}px;height:{bh}px;width:{largura}px;display:flex;flex-direction:column;justify-content:center;gap:{bh * .07}px">'
           f'{logo}<div style="font:400 {tam}px/1.35 Newsreader;color:{SUAVE};max-width:{largura}px">{tag}</div></div>')
    return pagina(w, h, fs + txt, PAPEL)


def avatar(fundo, cor, lado=1080):
    m = mono_svg(cor, lado * .5)
    return pagina(lado, lado, f'<div style="width:{lado}px;height:{lado}px;display:grid;place-items:center"><div style="transform:translateY(-{lado * .01}px)">{m}</div></div>', fundo)


def destaque(fundo, conteudo):
    return pagina(1080, 1920, f'<div style="width:1080px;height:1920px;display:grid;place-items:center">{conteudo}</div>', fundo)


def naipe_svg(nome, lado, cor=None):
    d, c, _ = NAIPES[nome]
    return f'<svg viewBox="0 0 48 48" style="width:{lado}px;height:{lado}px;display:block"><g fill="{cor or c}">{d}</g></svg>'


def paleta():
    cores = [("papel", PAPEL, "Fundo padrão"), ("papel-2", PAPEL2, "Faixas e caixas"), ("tinta", TINTA, "Texto e marca"),
             ("tinta-suave", SUAVE, "Texto secundário"), ("linha", LINHA, "Só fios"), ("ocre-airbel", OCRE, "Só preenchimento"),
             ("ocre-texto", OCRE_TEXTO, "Ocre como texto"), ("verde-veneziana", VERDE, "Botões, avatar, verso"),
             ("vermelho-naipe", VERMELHO, "Só Rodas e Chamas"), ("violeta-carimbo", VIOLETA, "Só carimbo")]
    cel = "".join(
        f'<div><div style="height:220px;background:{h};box-shadow:inset 0 0 0 1px {LINHA}"></div>'
        f'<div style="font:700 20px/26px Archivo;letter-spacing:1.5px;text-transform:uppercase;margin-top:16px">{n}</div>'
        f'<div style="font:700 22px/28px \'Courier Prime\';color:{VIOLETA}">{h}</div>'
        f'<div style="font:400 20px/26px Newsreader;color:{SUAVE}">{u}</div></div>' for n, h, u in cores)
    return pagina(1920, 1080, f'<div style="padding:72px;color:{TINTA}"><div style="font:700 22px Archivo;letter-spacing:2px;text-transform:uppercase;color:{SUAVE};margin-bottom:40px">Paleta do Villa e do Global Village</div><div style="display:grid;grid-template-columns:repeat(5,1fr);gap:40px 32px">{cel}</div></div>', PAPEL)


def gerar():
    if os.path.exists(SAIDA):
        shutil.rmtree(SAIDA)
    pastas = {}

    def caminho(*partes):
        p = os.path.join(SAIDA, *partes)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        pastas[p] = True
        return p

    # Avatares (Instagram, LinkedIn, X, Substack, WhatsApp, YouTube, Facebook).
    render(avatar(VERDE, PAPEL), caminho("villa", "avatar", "villa-avatar-verde-1080.png"), 1080, 1080)
    render(avatar(PAPEL, TINTA), caminho("villa", "avatar", "villa-avatar-papel-1080.png"), 1080, 1080)
    render(avatar(VERDE, PAPEL), caminho("global-village", "avatar", "gv-avatar-verde-1080.png"), 1080, 1080)
    render(avatar(TINTA, PAPEL), caminho("global-village", "avatar", "gv-avatar-tinta-1080.png"), 1080, 1080)

    # Capas e banners.
    formatos = [
        ("linkedin", "linkedin-capa-pagina-1128x191.png", 1128, 191, None, 2, 300),
        ("x", "x-capa-1500x500.png", 1500, 500, None, 2, None),
        ("facebook", "facebook-capa-1640x624.png", 1640, 624, None, 2, 180),
        ("youtube", "youtube-banner-2560x1440.png", 2560, 1440, (508, 423), 2, 540),
        ("substack", "substack-previa-social-1200x630.png", 1200, 630, None, 3, None),
        ("substack", "substack-cabecalho-email-1100x220.png", 1100, 220, None, 2, None),
    ]
    for marca in MARCAS:
        pref = "villa" if marca == "villa" else "gv"
        for lingua in MARCAS[marca]["tagline"]:
            suf = "" if lingua == "pt" else "-en"
            for rede, nome, w, h, banda, linhas, esq in formatos:
                render(banner(marca, lingua, w, h, banda, linhas, esq, 2053 if rede == "youtube" else None), caminho(marca, rede, f"{pref}-{nome.replace('.png', suf + '.png')}"), w, h)

    # Destaques do Instagram do Villa: os quatro naipes e a casa.
    for nome in NAIPES:
        render(destaque(PAPEL2, naipe_svg(nome, 380)), caminho("villa", "instagram", f"villa-destaque-{nome}-1080x1920.png"), 1080, 1920)
    render(destaque(VERDE, mono_svg(PAPEL, 420)), caminho("villa", "instagram", "villa-destaque-villa-1080x1920.png"), 1080, 1920)
    render(destaque(VERDE, mono_svg(PAPEL, 420)), caminho("global-village", "instagram", "gv-destaque-verde-1080x1920.png"), 1080, 1920)
    render(destaque(OCRE, mono_svg(TINTA, 420)), caminho("global-village", "instagram", "gv-destaque-ocre-1080x1920.png"), 1080, 1920)
    render(destaque(TINTA, mono_svg(PAPEL, 420)), caminho("global-village", "instagram", "gv-destaque-tinta-1080x1920.png"), 1080, 1920)
    render(destaque(PAPEL2, mono_svg(TINTA, 420)), caminho("global-village", "instagram", "gv-destaque-papel-1080x1920.png"), 1080, 1920)

    # Seções do Global Village no Substack (já existentes no repositório).
    for lg in ("pt", "en"):
        shutil.copy(os.path.join(RAIZ, "brand", "substack", f"gv-secao-{lg}.png"), caminho("global-village", "substack", f"gv-secao-substack-{lg}-1024.png"))

    # Logos em PNG transparente e SVG.
    for cor, nome in ((TINTA, "tinta"), (PAPEL, "papel")):
        render(pagina(1810, 500, f'<div style="padding:0">{word_svg(cor, 500)}</div>', "transparent"), caminho("villa", "logos", f"villa-wordmark-{nome}.png"), 1810, 500, True)
        render(pagina(804, 900, mono_svg(cor, 900), "transparent"), caminho("villa", "logos", f"villa-monograma-{nome}.png"), 804, 900, True)
        render(pagina(1500, 300, f'<div style="height:300px;display:flex;align-items:center">{gv_lockup(cor, 170)}</div>', "transparent"),
               caminho("global-village", "logos", f"gv-logo-{nome}.png"), 1500, 300, True)
    for f in ("villa-wordmark.svg", "villa-wordmark-papel.svg", "villa-monograma.svg", "villa-favicon.svg"):
        shutil.copy(os.path.join(RAIZ, "brand", "villa", "logos", f), caminho("villa", "logos", f))
    render(avatar(VERDE, PAPEL, 1024), caminho("villa", "logos", "villa-icone-1024.png"), 1024, 1024)
    for nome in NAIPES:
        render(pagina(512, 512, naipe_svg(nome, 512), "transparent"), caminho("villa", "naipes", f"naipe-{nome[:-1] if nome != 'arvores' else 'arvore'}.png"), 512, 512, True)
    for f in os.listdir(os.path.join(RAIZ, "brand", "villa", "naipes")):
        shutil.copy(os.path.join(RAIZ, "brand", "villa", "naipes", f), caminho("villa", "naipes", f))

    # Paleta.
    render(paleta(), caminho("paleta", "paleta.png"), 1920, 1080)


def zipar():
    if os.path.exists(ZIP):
        os.remove(ZIP)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for base, _, arquivos in os.walk(SAIDA):
            for a in sorted(arquivos):
                if a.startswith("."):
                    continue
                p = os.path.join(base, a)
                z.write(p, os.path.join("kit-identidade-villa-global-village", os.path.relpath(p, SAIDA)))


GUIA_LINHAS = [
    ("Villa", [
        ("Foto de perfil em todas as redes (Instagram, LinkedIn, X, Substack, YouTube, Facebook, WhatsApp)", "villa/avatar/villa-avatar-verde-1080.png", "As redes cortam em círculo, e o monograma já cabe inteiro. A versão em papel serve para fundos escuros."),
        ("LinkedIn, capa da página", "villa/linkedin/villa-linkedin-capa-pagina-1128x191.png", "O logotipo da página cobre o canto inferior esquerdo, por isso o texto começa mais à direita."),
        ("X, cabeçalho", "villa/x/villa-x-capa-1500x500.png", ""),
        ("Facebook, capa", "villa/facebook/villa-facebook-capa-1640x624.png", ""),
        ("YouTube, banner do canal", "villa/youtube/villa-youtube-banner-2560x1440.png", "O nome fica dentro da área de 1546 × 423 px que aparece em todos os aparelhos."),
        ("Substack do Projeto Villa, logo e wordmark", "villa/avatar/villa-avatar-verde-1080.png", "No campo do wordmark, use logos/villa-wordmark-tinta.png."),
        ("Substack, imagem de compartilhamento", "villa/substack/villa-substack-previa-social-1200x630.png", "É a imagem que aparece quando alguém compartilha a página da publicação."),
        ("Substack, cabeçalho dos e-mails", "villa/substack/villa-substack-cabecalho-email-1100x220.png", "Se o Substack pedir outra medida, use o wordmark transparente."),
        ("Instagram, capas dos destaques", "villa/instagram/villa-destaque-arvores-1080x1920.png", "Uma capa por naipe (Árvores, Rodas, Estrelas e Chamas) e uma com o monograma para o destaque sobre o Villa."),
    ]),
    ("Global Village", [
        ("Foto de perfil", "global-village/avatar/gv-avatar-tinta-1080.png", "O ícone oficial é o verde, igual ao do Villa. Quando as duas contas aparecem lado a lado, como no Instagram, use o fundo tinta no Global Village para diferenciar."),
        ("LinkedIn, capa da página", "global-village/linkedin/gv-linkedin-capa-pagina-1128x191.png", "Todas as capas do Global Village têm versão em inglês, com -en no nome."),
        ("X, cabeçalho", "global-village/x/gv-x-capa-1500x500.png", ""),
        ("Facebook, capa", "global-village/facebook/gv-facebook-capa-1640x624.png", ""),
        ("YouTube, banner do canal", "global-village/youtube/gv-youtube-banner-2560x1440.png", ""),
        ("Substack, seções Global Village e Global Village English", "global-village/substack/gv-secao-substack-pt-1024.png", "A versão em inglês é gv-secao-substack-en-1024.png."),
        ("Substack ou site, imagem de compartilhamento", "global-village/substack/gv-substack-previa-social-1200x630.png", ""),
        ("Instagram, capas dos destaques", "global-village/instagram/gv-destaque-verde-1080x1920.png", "Quatro cores (verde, ocre, tinta e papel) para separar os destaques sem criar ícones novos."),
    ]),
]


def guia():
    secoes = ""
    for marca, linhas in GUIA_LINHAS:
        corpo = ""
        for onde, arq, nota in linhas:
            corpo += (f'<tr><td class="th"><img src="file://{os.path.join(SAIDA, arq)}"></td>'
                      f'<td><b>{onde}</b><br><code>{arq}</code>{"<br><span>" + nota + "</span>" if nota else ""}</td></tr>')
        secoes += f'<h2>{marca}</h2><table>{corpo}</table>'
    html = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}
@page{{size:A4;margin:16mm 16mm}} html,body{{overflow:visible;background:#fff;color:{TINTA};font:400 10.5pt/1.45 Newsreader}}
h1{{font:500 30pt/1.05 Newsreader;margin:0 0 6pt}} h2{{font:700 10pt Archivo;letter-spacing:1.4pt;text-transform:uppercase;color:{SUAVE};margin:20pt 0 8pt;border-top:1.5pt solid {TINTA};padding-top:8pt}}
.k{{font:700 9pt 'Courier Prime';color:{VIOLETA};letter-spacing:.6pt}} p{{margin:0 0 8pt;max-width:150mm}}
table{{border-collapse:collapse;width:100%}} td{{border-bottom:.6pt solid {LINHA};padding:6pt 8pt 6pt 0;vertical-align:top}}
td.th{{width:46mm}} td.th img{{max-width:44mm;max-height:24mm;display:block;box-shadow:0 0 0 .5pt {LINHA}}}
code{{font:400 8pt 'Courier Prime';color:{SUAVE}}} td span{{color:{SUAVE};font-size:9.5pt}} b{{font-weight:600}}
ul{{margin:0;padding-left:14pt;max-width:160mm}} li{{margin-bottom:4pt}} a{{color:{VERDE}}}
tr{{break-inside:avoid}}
</style></head><body>
<div class="k">28.XI.2026</div>
<h1>Kit de identidade para as redes</h1>
<p>Este pacote traz as imagens prontas para atualizar os perfis do Villa e do Global Village com a identidade aprovada em 28 de novembro de 2026, em que o plátano do jardim de Air-Bel ocupa o lugar da antiga fechadura. Cada linha abaixo diz em que campo de cada rede o arquivo entra. As medidas seguem o que as redes pedem hoje, e as imagens têm folga para os cortes que elas fazem.</p>
{secoes}
<h2>Arquivos de apoio</h2>
<ul>
<li><code>villa/logos/</code> traz o wordmark, o monograma e o ícone em PNG transparente e em SVG, em tinta e em papel. <code>global-village/logos/</code> traz o logotipo do Global Village nas mesmas duas cores.</li>
<li><code>villa/naipes/</code> traz os quatro naipes e o carimbo, em SVG e PNG.</li>
<li><code>paleta/paleta.png</code> mostra as dez cores com o código de cada uma.</li>
<li>As fontes são gratuitas e estão no Google Fonts, prontas para instalar ou usar no Canva: <a href="https://fonts.google.com/specimen/Newsreader">Newsreader</a> para títulos e textos, <a href="https://fonts.google.com/specimen/Archivo">Archivo</a> para rótulos e botões, e <a href="https://fonts.google.com/specimen/Courier+Prime">Courier Prime</a> para datas e carimbos.</li>
</ul>
<h2>Regras que valem em qualquer peça</h2>
<ul>
<li>O wordmark e o monograma aparecem só em tinta ou em papel, sem contorno, sombra ou outra cor. Sobre foto, sempre com um bloco de cor por baixo.</li>
<li>Os cantos são retos e não há sombras nem degradês.</li>
<li>O ocre é só preenchimento, com tinta por cima. O vermelho aparece só nos naipes Rodas e Chamas, e o violeta só no carimbo, uma vez por peça.</li>
<li>Cada peça leva no máximo uma referência perceptível a Air-Bel (um naipe, um carimbo ou a fachada).</li>
<li>Datas de carimbo usam o mês em algarismos romanos, como 28.XI.2026.</li>
</ul>
</body></html>"""
    tmp = os.path.join(SAIDA, ".guia.html")
    with open(tmp, "w") as f:
        f.write(html)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--virtual-time-budget=4000",
                    "--no-pdf-header-footer", f"--print-to-pdf={os.path.join(SAIDA, 'Guia do kit.pdf')}", "file://" + tmp],
                   check=True, stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    os.remove(tmp)


if __name__ == "__main__":
    gerar()
    guia()
    zipar()
    print("kit em", ZIP)
