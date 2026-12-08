# Site CRIVIA padrão

Engenharia para decisão. Este repositório guarda o site da CRIVIA Engenharia Consultiva.

**O site oficial é a pasta `site_crivia_padrao/`.** É HTML, CSS e JavaScript simples, sem etapa de construção. Quem abrir o repositório deve começar por ela.

## Como abrir o site

Qualquer uma das três formas serve. As três servem a mesma pasta.

| Onde | O que fazer |
|---|---|
| Windows | Dê dois cliques em `Abrir site.bat`. |
| Git Bash | `python -I Site_crivia.py` |
| VS Code | Menu *Terminal*, *Executar tarefa*, **Abrir Site CRIVIA padrão (porta 8080)** |

O endereço é `http://localhost:8080/index.html`. Para encerrar, feche a janela ou use `Ctrl+C`.

## Como testar

```
python -I -m unittest discover -s tests -v
```

No VS Code: *Terminal*, *Executar tarefa*, **Rodar os testes**. O teste do site confere se todas as páginas, imagens e fontes existem, se o WhatsApp e o e-mail estão certos, se nada do que foi retirado voltou e se o servidor entrega as páginas.

## Estrutura da página (revisão editorial de 23/11/2026)

A ordem segue o estudo de Brecha de Mercado e Governante: início (`#inicio`), Como atuamos (`#metodo`, com `#visao` como âncora de compatibilidade), Experiência (`#experiencia`), Soluções (`#catalogo`, com as quatro frentes, a Frente 04 `#frente-entrega-cliente` e a busca `#busca-norma` no fim), entradas 18, 19 e 20 (`#produto-1`, `#produto-2`, `#produto-3`), Sobre (`#sobre`) e fechamento (`#contato`). Cada produto mostra quatro respostas: o que você recebe, como fazemos, o que melhora para você e por que escolher a CRIVIA (campo `apresentacao` do catálogo público). Entregas não citam número de páginas: são documentos e boletins, impressos ou digitais, no formato definido para cada serviço.

## Mapa das pastas

| Pasta ou arquivo | Para que serve |
|---|---|
| `site_crivia_padrao/` | O site oficial (`index.html`, `aviso-privacidade.html`, `styles.css`, `app.js`, `assets/`). |
| `site_crivia_padrao/catalogo-publico.json` e `scripts/gerar_catalogo.py` | Projeção pública do catálogo (21 ofertas: 18 cards em 4 frentes + entradas 18, 19 e 20). O bloco `CATALOGO` do `app.js` é gerado a partir dele: edite o JSON e rode `python -I scripts/gerar_catalogo.py`. Cada oferta carrega também `normas_e_referencias` (revisão R03), que alimenta o bloco "Normas e aplicação no serviço" e a busca "Procura um serviço por norma?" (fim do catálogo): não remova esses campos ao regenerar. |
| `Site_crivia.py` | Serve o site padrão. Com `--antigo`, gera e serve o site anterior (modelo Auralis). |
| `Abrir site.bat` | Atalho do Windows para abrir o site padrão. |
| `index.html` (raiz) | Leva ao `site_crivia_padrao/`. Serve também para a página do GitHub. |
| `site/`, `assets/`, `cenario/`, `servidor/`, `google-apps-script/` | Site anterior e o que ele usava (formulário e servidor de contatos). Não fazem parte do site padrão. |
| `arquivo/` | Versões antigas guardadas (`index_antigo.html`, backup do `Site_crivia.py`). |
| `docs/` | Fluxo de trabalho (`docs/fluxo-de-trabalho.md`). Os demais documentos tratam do formulário "Apresentar meu cenário" do site anterior e não valem para o site padrão. |
| `experiencias/experiencias.json` e `scripts/gerar_experiencias.py` | Casos da dobra Experiência e páginas `site_crivia_padrao/experiencias/*.html`. Edite o JSON e rode `Gerar experiencias.bat`. Instruções em `experiencias/LEIA-ME.md`. |
| `scripts/gerar_servicos.py` | Gera `site_crivia_padrao/servicos/*.html` (uma página por serviço, 21), `servicos/index.html`, `404.html` e `sitemap.xml` a partir do `catalogo-publico.json`. Não edite essas páginas à mão. |
| `scripts/versionar_assets.py` | Atualiza o `?v=` de `styles.css` e `app.js` no `index.html`. Rode depois de editar CSS ou JS. |
| `Publicar site.bat` | Publica: envia o `main` ao GitHub e a pasta `site_crivia_padrao` ao ramo `gh-pages`. Só funciona no ramo `main`. |
| `tests/` | Testes automáticos. |

## Ordem ao mudar o catálogo, o CSS ou o JavaScript

1. Edite `catalogo-publico.json` (ou `styles.css`, `app.js`).
2. `python -I scripts/gerar_catalogo.py` (atualiza o `app.js` e o catálogo estático do `index.html`).
3. `python -I scripts/versionar_assets.py` (atualiza o `?v=`).
4. `python -I scripts/gerar_servicos.py` e `python -I scripts/gerar_experiencias.py` (páginas, 404 e sitemap).
5. Rode os testes. Os de `tests/test_seo.py` conferem título único, canonical, sitemap, noindex, páginas órfãs e alt.

A lista de endereços para a Inspeção de URL está em `docs/urls-para-inspecao.md`.

## Como publicar

O site é servido pelo GitHub Pages a partir do ramo `gh-pages`, com o domínio `www.criviaengenharia.com.br` (DNS no Registro.br). Depois do OK de Bruno Malta: rode os testes, `python -I scripts/versionar_assets.py` e dê dois cliques em `Publicar site.bat` (ou `git push origin main` e `git subtree push --prefix site_crivia_padrao origin gh-pages`). A mudança aparece em 1 a 2 minutos. Mudanças grandes são feitas antes numa cópia separada (`git worktree`), em outro ramo.

## Regras do projeto

- O ramo principal se chama **`main`**. Não existe `master`.
- Nada vai para a hospedagem sem o OK de Bruno Malta.
- Não inventar números. Os valores dos painéis do site são **exemplo ilustrativo** até haver confirmação.
- O Aviso de Privacidade está **em revisão jurídica**. Não afirmar conformidade com lei alguma.
- O contato é feito por WhatsApp e e-mail. Não há formulário nem servidor de contatos no site padrão.

## Contato e conteúdo que não mudam sem decisão

- WhatsApp: `5527996971800`, definido em `WHATS` no `site_crivia_padrao/app.js`.
- E-mail: `contato@criviaengenharia.com.br`.
- Localização no rodapé: Serra, Espírito Santo, Brasil.

Para o passo a passo de Git, VS Code e GitHub, veja `docs/fluxo-de-trabalho.md`.
