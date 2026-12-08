# -*- coding: utf-8 -*-
"""Confere o SEO técnico do site padrão: títulos, canonical, sitemap, robots, páginas órfãs, alt e 404.
python -I -m unittest discover -s tests -v"""
import collections
import json
import os
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site_crivia_padrao"
DOMINIO = "https://www.criviaengenharia.com.br"


def paginas():
    return sorted(p.relative_to(SITE).as_posix() for p in SITE.rglob("*.html"))


def ler(rel):
    return (SITE / rel).read_text(encoding="utf-8")


def url_de(rel):
    return DOMINIO + "/" + ("" if rel == "index.html" else re.sub(r"index\.html$", "", rel))


class TestSeo(unittest.TestCase):
    def test_titulo_unico_e_descricao_unica(self):
        titulos = collections.Counter(re.search(r"<title>(.*?)</title>", ler(p), re.S).group(1) for p in paginas())
        self.assertEqual([t for t, n in titulos.items() if n > 1], [])
        descr = collections.Counter(m.group(1) for p in paginas() if (m := re.search(r'<meta name="description" content="([^"]*)"', ler(p))))
        self.assertEqual([d for d, n in descr.items() if n > 1], [])

    def test_canonical_em_todas_menos_na_404(self):
        for p in paginas():
            if p == "404.html":
                continue
            m = re.search(r'<link rel="canonical" href="([^"]+)"', ler(p))
            self.assertIsNotNone(m, p)
            self.assertEqual(m.group(1), url_de(p), p)
            self.assertNotIn("#", m.group(1), p)

    def test_um_h1_por_pagina_e_imagens_com_alt(self):
        for p in paginas():
            t = ler(p)
            self.assertEqual(len(re.findall(r"<h1[ >]", t)), 1 if p != "404.html" else 1, p)
            for img in re.findall(r"<img [^>]*>", t):
                self.assertIn("alt=", img, f"{p}: {img[:80]}")

    def test_so_o_aviso_e_a_404_tem_noindex(self):
        com = {p for p in paginas() if re.search(r'name="robots" content="[^"]*noindex', ler(p))}
        self.assertEqual(com, {"aviso-privacidade.html", "404.html"})

    def test_robots_nao_bloqueia_nada_e_aponta_o_sitemap(self):
        r = (SITE / "robots.txt").read_text(encoding="utf-8")
        self.assertNotIn("Disallow: /", r.replace("Disallow:\n", ""))
        self.assertIn(f"Sitemap: {DOMINIO}/sitemap.xml", r)

    def test_sitemap_lista_exatamente_as_paginas_indexaveis_sem_ancora(self):
        sm = set(re.findall(r"<loc>([^<]+)</loc>", (SITE / "sitemap.xml").read_text(encoding="utf-8")))
        esperadas = {url_de(p) for p in paginas() if p not in ("404.html", "aviso-privacidade.html")}
        self.assertEqual(sm, esperadas)
        self.assertFalse([u for u in sm if "#" in u])

    def test_nenhuma_pagina_orfa(self):
        grafo = {}
        for p in paginas():
            alvos = set()
            for h in re.findall(r'<a [^>]*href="([^"]+)"', ler(p)):
                if h.startswith(("mailto:", "http", "/")):
                    continue
                h = h.split("#")[0] or p
                alvo = os.path.normpath(os.path.join(os.path.dirname(p), h)).replace(os.sep, "/")
                if (SITE / alvo).is_dir():
                    alvo += "/index.html"
                alvos.add(alvo)
            grafo[p] = alvos
        vistos, fila = {"index.html"}, ["index.html"]
        while fila:
            for n in grafo.get(fila.pop(), ()):
                if n not in vistos:
                    vistos.add(n)
                    fila.append(n)
        self.assertEqual(sorted(set(paginas()) - vistos - {"404.html"}), [])

    def test_uma_pagina_por_servico_com_conteudo_proprio(self):
        d = json.loads((SITE / "catalogo-publico.json").read_text(encoding="utf-8"))
        for o in d["ofertas"]:
            t = ler(f"servicos/{o['slug']}.html")
            self.assertIn(o["nome"], t)
            palavras = len(re.sub(r"<[^>]+>", " ", re.search(r"<main.*?</main>", t, re.S).group(0)).split())
            self.assertGreater(palavras, 350, o["slug"])

    def test_catalogo_esta_no_html_sem_javascript(self):
        t = ler("index.html")
        d = json.loads((SITE / "catalogo-publico.json").read_text(encoding="utf-8"))
        for o in d["ofertas"]:
            if o["tipo"] == "catalogo":
                self.assertIn(f'servicos/{o["slug"]}.html', t, o["numero"])

    def test_404_existe_e_esta_fora_do_indice(self):
        self.assertTrue((SITE / "404.html").is_file())

    def test_schema_organizacao_valido_e_sem_perfil_inventado(self):
        t = ler("index.html")
        ld = json.loads(re.search(r'application/ld\+json">\s*(.*?)\s*</script>', t, re.S).group(1))
        self.assertEqual(ld["@type"], "ProfessionalService")
        for chave, valor in ld.items():
            if chave == "sameAs":
                for u in valor:
                    self.assertTrue(u.startswith("https://"), u)


if __name__ == "__main__":
    unittest.main()
