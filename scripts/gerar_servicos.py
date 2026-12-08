# -*- coding: utf-8 -*-
"""Gera uma página por serviço, o índice /servicos/ e o sitemap.xml do site da CRIVIA.

Fonte única: site_crivia_padrao/catalogo-publico.json (a mesma projeção pública do catálogo).
Saída:
  - site_crivia_padrao/servicos/<nome-do-servico>.html   (21 páginas, uma por oferta)
  - site_crivia_padrao/servicos/index.html               (lista de todos os serviços)
  - site_crivia_padrao/sitemap.xml                       (home, serviços, experiências)

Cada página usa só os textos do catálogo. Não há dado novo nem texto repetido entre páginas:
título, descrição, problema, entrega, etapas e normas vêm de campos próprios de cada oferta.

Uso:  python -I scripts/gerar_servicos.py   (depois de scripts/gerar_catalogo.py)
"""
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
SITE = RAIZ / "site_crivia_padrao"
JSON_PUBLICO = SITE / "catalogo-publico.json"
SAIDA = SITE / "servicos"
INDEX = SITE / "index.html"
DOMINIO = "https://www.criviaengenharia.com.br"
WHATS = "5527996971800"
EMAIL = "contato@criviaengenharia.com.br"

TIPOS = {
    "norma_ABNT_ou_serie": "Norma ABNT",
    "norma_ISO_internacional": "Norma ISO",
}


def e(t):
    return html.escape(str(t), quote=True)


def versao_css():
    m = re.search(r"styles\.css\?v=([0-9a-z]+)", INDEX.read_text(encoding="utf-8"))
    return m.group(1) if m else "1"


def corta(texto, limite=158):
    if len(texto) <= limite:
        return texto
    t = texto[:limite].rsplit(" ", 1)[0].rstrip(",;:.")
    return t + "…"


def lista(itens):
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in itens) + "</ul>"


def condicional(r):
    return bool(re.match(r"^modulo_", r["papel_no_servico"])) or r["papel_no_servico"] in (
        "complementar_condicional",
        "servico_adicional",
    )


def normas(o):
    nr = o["normas_e_referencias"]
    refs = nr["referencias"]
    s = [f'<section><h2>{e(nr["titulo"])}</h2><p>{e(nr["objetivo"])}</p>',
         f'<p><b>Critérios principais:</b> {e(nr["criterios_principais"])}</p>']
    if refs:
        s.append("<ul>")
        for r in refs:
            tipo = TIPOS.get(r["tipo"], r["tipo"].replace("_", " "))
            extra = " · condicional ou atividade adicional" if condicional(r) else ""
            partes = ""
            if r.get("partes_detalhadas"):
                partes = "<p><b>Partes identificadas</b> (sem impor uma edição única à série): " + "; ".join(
                    f'{e(x["codigo"])} ({e(x["assunto"])})' for x in r["partes_detalhadas"]
                ) + ".</p>"
            s.append(
                f'<li><strong>{e(r["codigo"])} — {e(r["nome"])}</strong> <span class="srv-tag">{e(tipo)}{extra}</span>'
                f'<p>{e(r["aplicacao"])}</p><p><b>Entrega:</b> {e(r["entrega_vinculada"])}</p>'
                f'<p><b>Alcance:</b> {e(r["condicao"])}</p>{partes}</li>'
            )
        s.append("</ul>")
    s.append(f'<p class="srv-alcance">{e(nr["alcance"])}</p></section>')
    return "".join(s)


def rodape():
    return (
        '<footer class="legal-foot"><p>CRIVIA Engenharia Consultiva Ltda. · Serra, Espírito Santo, Brasil · '
        f'<a href="mailto:{EMAIL}">{EMAIL}</a></p>'
        '<p><a href="../index.html">Página inicial</a> · <a href="index.html">Todos os serviços</a> · '
        '<a href="../aviso-privacidade.html">Aviso de privacidade</a></p></footer>'
    )


def cabecalho_pagina(titulo, descricao, url, v, extra_head=""):
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{e(descricao)}">
  <meta name="theme-color" content="#020812">
  <meta name="color-scheme" content="dark">
  <title>{e(titulo)}</title>
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="CRIVIA Engenharia Consultiva">
  <meta property="og:title" content="{e(titulo)}">
  <meta property="og:description" content="{e(descricao)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{DOMINIO}/assets/logo-full.png">
  <link rel="icon" href="../assets/images/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="../assets/fonts/PlusJakartaSans-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="../styles.css?v={v}">
{extra_head}</head>
<body class="legal-page servico-page">
  <!-- Página gerada por scripts/gerar_servicos.py a partir de catalogo-publico.json. Não editar à mão. -->
  <a class="skip-link" href="#conteudo">Ir para o conteúdo</a>
  <header class="masthead">
    <a class="brand" href="../index.html" aria-label="CRIVIA — página inicial"><img src="../assets/logo-icon.png" alt="" width="38" height="38"><span><b>CRIVIA</b><small>ENGENHARIA CONSULTIVA</small></span></a>
    <nav aria-label="Navegação da página"><a href="../index.html">PÁGINA INICIAL</a><a href="index.html">SERVIÇOS</a><a href="../index.html#contato">FALAR COM A CRIVIA</a></nav>
  </header>
"""


def pagina(o, dados, por_numero, grupos_nome, v):
    ap = o["apresentacao"]
    d = ap["detalhe"]
    r = ap["resumo"]
    arq = o["slug"] + ".html"
    url = f"{DOMINIO}/servicos/{arq}"
    titulo = f'{o["nome"]} | CRIVIA Engenharia Consultiva'
    descricao = corta(f'{ap["chamada"]} {ap["quando"]}')
    assunto = f'{o["numero"]} — {o["nome"]}'
    zap = f"https://wa.me/{WHATS}?text=" + quote(f"Olá, vim pelo site da CRIVIA e quero conversar sobre: {assunto}.")
    grupo = next((g for g in dados["grupos"] if o["numero"] in g["ns"]), None)
    irmaos = [por_numero[n] for n in (grupo["ns"] if grupo else []) if n != o["numero"]]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "name": o["nome"],
                "description": ap["chamada"],
                "url": url,
                "inLanguage": "pt-BR",
                "areaServed": {"@type": "Country", "name": "Brasil"},
                "provider": {"@type": "ProfessionalService", "name": "CRIVIA Engenharia Consultiva", "url": DOMINIO + "/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Serviços", "item": DOMINIO + "/servicos/"},
                    {"@type": "ListItem", "position": 3, "name": o["nome"], "item": url},
                ],
            },
        ],
    }
    head_extra = '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
    estado = f'<p class="legal-status">{e(o["estado_publico"])}</p>' if o.get("estado_publico") else ""
    outros = "".join(f'<li><a href="{x["slug"]}.html">{e(x["nome"])}</a></li>' for x in irmaos)
    demo = ""
    if o["tipo"] == "entrada":
        demo = f'<p>Há uma demonstração ilustrativa deste trabalho na <a href="../index.html#{e(o["anchor"])}">página inicial</a>.</p>'
    corpo = f"""
  <main class="legal" id="conteudo">
    <nav class="srv-trilha" aria-label="Você está em"><a href="../index.html">Início</a> › <a href="index.html">Serviços</a> › <span>{e(o["nome"])}</span></nav>
    <p class="section-code">{e(grupos_nome.get(grupo["id"], "") if grupo else "Trabalho de entrada")}</p>
    <h1>{e(o["nome"])}</h1>
    <p class="legal-lead">{e(ap["chamada"])}</p>
    {estado}

    <section><h2>Quando faz sentido</h2><p>{e(ap["quando"])}</p><p><b>O problema:</b> {e(o["dor"])}</p></section>

    <section><h2>O que você recebe</h2><p>{e(r["entrega"])}</p><p><b>Entregas:</b></p>{lista([x.strip() for x in o["entregas"].rstrip(".").split(";") if x.strip()])}<p>{e(d["entrega"])}</p></section>

    <section><h2>Como fazemos</h2><p>{e(r["como"])}</p><ol>{"".join(f"<li>{e(x)}</li>" for x in d["como"])}</ol></section>

    <section><h2>O que melhora para você</h2><p><b>Para a empresa:</b> {e(d["empresa"])}</p><p><b>Para o profissional:</b> {e(d["profissional"])}</p><p><b>Para quem recebe a entrega:</b> {e(d["destinatario"])}</p>{lista(o["beneficios"])}</section>

    <section><h2>Para quem é</h2><p><b>Quem decide:</b> {e(o["para_quem"]["decisor"])}</p><p><b>Quem presta o serviço a um cliente:</b> {e(o["para_quem"]["prestadora"])}</p></section>

    <section><h2>Por que a CRIVIA</h2><p>{e(d["por_que_crivia"])}</p></section>

    {normas(o)}

    <section><h2>Limites do trabalho</h2><p><b>Fora do escopo:</b> {e(o["limites"])}</p><p>{e(o["disponibilidade"])}</p></section>

    <section class="srv-cta"><h2>{e(o["cta"])}</h2><p>{e(ap["frase_acao"])}</p>
      <p><a class="button button--primary" href="{zap}" target="_blank" rel="noopener">CHAMAR NO WHATSAPP <span>↗</span></a> <a class="button button--ghost" href="mailto:{EMAIL}?subject={quote("Contato pelo site — " + assunto)}">ESCREVER PARA {EMAIL.upper()}</a></p>
      <p class="srv-nota">A mensagem só é enviada quando você confirmar no WhatsApp ou no seu e-mail.</p>{demo}</section>

    <section><h2>Outros serviços {("de “" + e(grupos_nome[grupo["id"]]) + "”") if grupo else ""}</h2><ul>{outros or ""}</ul><p><a href="index.html">Ver todos os serviços</a></p></section>
  </main>
  {rodape()}
</body>
</html>
"""
    return arq, url, cabecalho_pagina(titulo, descricao, url, v, head_extra) + corpo


def indice(dados, por_numero, grupos_nome, v):
    url = f"{DOMINIO}/servicos/"
    titulo = "Serviços de engenharia consultiva | CRIVIA Engenharia Consultiva"
    descricao = "Os 21 serviços da CRIVIA em quatro frentes: antes de contratar, durante a execução, ativos e estudos, e entrega ao cliente."
    blocos = []
    for g in dados["grupos"]:
        itens = "".join(
            f'<li><a href="{por_numero[n]["slug"]}.html"><strong>{e(por_numero[n]["nome"])}</strong></a> — {e(por_numero[n]["apresentacao"]["chamada"])}</li>'
            for n in g["ns"]
        )
        blocos.append(f'<section><h2>{e(g["nome"])}</h2><ul>{itens}</ul></section>')
    entradas = [o for o in dados["ofertas"] if o["tipo"] == "entrada"]
    itens = "".join(
        f'<li><a href="{o["slug"]}.html"><strong>{e(o["nome"])}</strong></a> — {e(o["apresentacao"]["chamada"])}</li>' for o in entradas
    )
    blocos.insert(0, f'<section><h2>Trabalhos de entrada</h2><ul>{itens}</ul></section>')
    ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Início", "item": DOMINIO + "/"},
            {"@type": "ListItem", "position": 2, "name": "Serviços", "item": url},
        ],
    }
    head_extra = '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(",", ":")) + "</script>\n"
    corpo = f"""
  <main class="legal" id="conteudo">
    <nav class="srv-trilha" aria-label="Você está em"><a href="../index.html">Início</a> › <span>Serviços</span></nav>
    <p class="section-code">SERVIÇOS</p>
    <h1>Qual decisão ou entrega precisa avançar?</h1>
    <p class="legal-lead">Cada serviço define a pergunta, as entradas, as entregas, o aceite e os limites do trabalho. Escolha pela necessidade.</p>
    {"".join(blocos)}
  </main>
  {rodape()}
</body>
</html>
"""
    return url, cabecalho_pagina(titulo, descricao, url, v, head_extra) + corpo


def pagina_404(v):
    """Página exibida pelo GitHub Pages (com status 404) para qualquer endereço que não existe.
    Usa caminhos a partir da raiz, porque ela aparece em qualquer profundidade de endereço."""
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#020812">
  <meta name="color-scheme" content="dark">
  <title>Página não encontrada | CRIVIA Engenharia Consultiva</title>
  <link rel="icon" href="/assets/images/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/styles.css?v={v}">
</head>
<body class="legal-page">
  <!-- Página gerada por scripts/gerar_servicos.py. Não editar à mão. -->
  <header class="masthead">
    <a class="brand" href="/" aria-label="CRIVIA — página inicial"><img src="/assets/logo-icon.png" alt="" width="38" height="38"><span><b>CRIVIA</b><small>ENGENHARIA CONSULTIVA</small></span></a>
    <nav aria-label="Navegação da página"><a href="/">PÁGINA INICIAL</a><a href="/servicos/">SERVIÇOS</a></nav>
  </header>
  <main class="legal" id="conteudo">
    <p class="section-code">ERRO 404</p>
    <h1>Esta página não existe.</h1>
    <p class="legal-lead">O endereço pode ter mudado ou estar digitado errado. Volte à <a href="/">página inicial</a> ou veja a <a href="/servicos/">lista de serviços</a>.</p>
    <p class="legal-lead">Para falar com a CRIVIA: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </main>
</body>
</html>
"""


def sitemap(urls):
    linhas = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    linhas += [f"  <url><loc>{u}</loc></url>" for u in urls]
    linhas.append("</urlset>")
    return "\n".join(linhas) + "\n"


def main():
    dados = json.loads(JSON_PUBLICO.read_text(encoding="utf-8"))
    por_numero = {o["numero"]: o for o in dados["ofertas"]}
    grupos_nome = {g["id"]: g["nome"] for g in dados["grupos"]}
    v = versao_css()
    SAIDA.mkdir(exist_ok=True)
    esperados = {"index.html"}
    urls = [DOMINIO + "/", DOMINIO + "/servicos/"]
    slugs = set()
    for o in dados["ofertas"]:
        arq, url, texto = pagina(o, dados, por_numero, grupos_nome, v)
        if arq in slugs:
            raise SystemExit(f"Endereço repetido: {arq}")
        slugs.add(arq)
        (SAIDA / arq).write_text(texto, encoding="utf-8", newline="\n")
        esperados.add(arq)
        urls.append(url)
    (SITE / "404.html").write_text(pagina_404(v), encoding="utf-8", newline="\n")
    _url, texto = indice(dados, por_numero, grupos_nome, v)
    (SAIDA / "index.html").write_text(texto, encoding="utf-8", newline="\n")
    for velho in SAIDA.glob("*.html"):
        if velho.name not in esperados:
            velho.unlink()
    for p in sorted((SITE / "experiencias").glob("*.html")):
        urls.append(f"{DOMINIO}/experiencias/{p.name}")
    (SITE / "sitemap.xml").write_text(sitemap(urls), encoding="utf-8", newline="\n")
    print(f"{len(slugs)} páginas de serviço, índice /servicos/ e sitemap.xml com {len(urls)} endereços")


if __name__ == "__main__":
    main()
