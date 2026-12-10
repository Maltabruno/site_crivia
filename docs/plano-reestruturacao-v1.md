# Plano de reestruturação do site — Documento Diretor v1.0 (10/12/2026)

Status: Etapa 00 concluída (auditoria). Nenhuma alteração no site. Nada publicado.
Base de partida: ramo `claude/optimistic-dijkstra-13b68f`, a partir de `main` (commit fab2e9e). Reversão: `git checkout main` ou `git revert` dos commits do ramo. Os testes do site passam hoje (50 de 50).

## 1. Estrutura atual (Etapa 00)

Site de página única em `site_crivia_padrao/` (HTML, CSS e JS sem build). Rotas: `index.html`, `aviso-privacidade.html`, duas páginas em `experiencias/`. Contato: diálogo que monta mensagem para WhatsApp (`5527996971800`) e e-mail; sem formulário nem backend (o teste `test_nao_ha_formulario_nem_backend_de_captacao` trava isso). Catálogo: 21 ofertas em `catalogo-publico.json`, gerado para `app.js` por `scripts/gerar_catalogo.py`. Não há `sitemap.xml`, `robots.txt`, dados estruturados nem metadados por página.

| Atual | Seção do Diretor |
|---|---|
| 00 Início (H1 "Veja o que a obra ainda não revelou.") | Dobra 01 (H1 novo) e Dobra 05 (usa o H1 atual como título) |
| 01 Como atuamos | Dobra 05 (Método Sentinela) |
| 02 Experiência | Dobra 06 |
| 03 Soluções (4 frentes, 18 cards, busca por norma) | Dobras 02, 03, 04 e 07 (reagrupar) |
| 04–06 Produtos 18, 19, 20 | Páginas individuais (item 15) |
| 07 Sobre | Página "Sobre a CRIVIA" |
| 08 Contato | Dobra 08 |

## 2. Conflitos que exigem decisão (item 25.2 do Diretor)

1. **Números no Sobre** ("20 anos", "35 projetos", "R$ 380 mi"). O item 12.9 proíbe números sem validação documental. Há teste que os protege. Proposta: manter só "mais de 20 anos" se o currículo comprovar; retirar "35 projetos" e "R$ 380 mi" até haver atestado ou CAT.
2. **Selo BNI no rodapé** (home e as duas páginas de caso). O item 20.1 exclui afiliações a grupos de networking. Proposta: remover o selo e os arquivos `bni-*.png`.
3. **Formulário (item 14.7) × regra atual (sem formulário nem backend)**. Proposta: manter o diálogo atual, acrescentar nele o campo "Momento atual" (8 opções do 14.7) e cidade/UF, e montar a mensagem de WhatsApp e e-mail com esses campos. Não cria backend, não guarda dados, e preserva a integração que funciona. Se quiser formulário com armazenamento, é projeto à parte (LGPD, servidor), e o Aviso de Privacidade está em revisão jurídica.
4. **Vistoria de Recebimento (Dobra 03)** não existe no catálogo de 21 ofertas. O item 20.4 proíbe divulgar serviço não estruturado como produto consolidado. Preciso de: escopo, entregáveis, modalidade de contratação e responsabilidade técnica (ART). Até lá, a dobra pode entrar com o texto do Diretor e CTA para contato, sem preço e sem prazo.
5. **Arquitetura comercial (item 5) × catálogo numerado**. "Análise antes de construir" e "Acompanhamento e Verificação de Medições" não casam um a um com os números 01–21. Vou mapear cada card ao catálogo vigente (ex.: 18 Raio-X, 20 Planejamento e Medição, 19 Sentinela, 07 Custo para concluir) sem criar códigos novos (item 21.2).
6. **H1 duplicado de significado**. O H1 atual vai para a Dobra 05 como título de seção (H2). A página fica com um único H1 (item 7.8).
7. **Selos "exemplo"** (item 17.6): manter os rótulos "EXEMPLO ILUSTRATIVO" nos painéis do hero e adicionar nos novos.

## 3. Plano por arquivo

| Arquivo | Mudança |
|---|---|
| `site_crivia_padrao/index.html` | Reescrever as 8 dobras na ordem do item 6; menu do item 16.1; CTA de cabeçalho "Apresentar meu cenário"; meta title e description do item 19; remover selo BNI; rodapé conforme 16.4. |
| `site_crivia_padrao/styles.css` | Estilos dos cards de três caminhos, vistoria, planejamento e soluções complementares; sem mudar paleta nem fontes (Plus Jakarta Sans e Geist confirmadas). |
| `site_crivia_padrao/app.js` | Campo "Momento atual" e cidade/UF no diálogo; mensagem de WhatsApp contextualizada por card; manter `WHATS` e `EMAIL`. |
| `catalogo-publico.json` e `scripts/gerar_catalogo.py` | Sem remoção. O catálogo completo passa para a página "Soluções" (a Home deixa de ser catálogo). |
| `site_crivia_padrao/solucoes.html` (novo) | Catálogo das 4 frentes e busca por norma, movidos da Home com âncoras preservadas. |
| Páginas de serviço (novas) | `antes-de-construir.html`, `raio-x-propostas.html`, `vistoria-recebimento.html`, `planejamento-acompanhamento.html`, `diagnostico-sentinela.html`, `metodo-sentinela.html`, `solucoes-complementares.html`, com a estrutura do item 15.2. Podem sair em lote posterior (Etapa 10). |
| `sitemap.xml`, `robots.txt` (novos) | Etapa 11. |
| `tests/test_site_padrao.py` | Atualizar os testes que travam a ordem antiga, os números do Sobre e o selo; incluir testes de CTA sem destino inexistente, um único H1 e ausência de promessas do item 20.3. |
| `README.md` | Estrutura nova após homologação. |

URLs: as âncoras antigas (`#catalogo`, `#metodo`, `#produto-1..3`, `#visao`) continuam existindo (item 16.5) ou redirecionam por script para a nova página. O GitHub Pages não permite redirecionamento de servidor, então o redirecionamento de âncora é por JS.

## 4. Mapa de CTAs (item 18)

| Local | Texto | Destino |
|---|---|---|
| Cabeçalho | Apresentar meu cenário | diálogo de contato |
| Hero principal | Conversar sobre minha obra | diálogo de contato |
| Hero secundário | Conhecer nossas soluções | `#caminhos` (Dobra 02) |
| Vou construir | Quero planejar minha construção | diálogo, assunto "Antes de construir" |
| Vou executar | Quero organizar minha execução | diálogo, assunto "Planejamento" |
| Minha obra tem um problema | Quero entender o problema | diálogo, assunto "Diagnóstico Sentinela" |
| Vistoria | Solicitar minha vistoria; Entender como funciona | diálogo; âncora da dobra 03 |
| Planejamento | Quero acompanhar minha obra | diálogo, assunto "Acompanhamento" |
| Sentinela | Apresentar meu cenário; Conhecer o Método Sentinela | diálogo; página do método |
| Experiência | Conhecer a CRIVIA | página Sobre |
| Complementares | Conhecer soluções documentais, visuais, aplicações de IA | `solucoes.html` com âncora |
| Contato final | Apresentar meu cenário; Conversar pelo WhatsApp | diálogo; wa.me com a mensagem do item 14.9 |

## 5. Ordem de execução proposta

1. Corrigir os conflitos 1 a 4 (decisão sua).
2. Home em 8 dobras (Etapas 01 a 09), um commit por dobra, testes a cada commit.
3. `solucoes.html` e páginas de serviço (Etapa 10).
4. SEO, acessibilidade e desempenho (Etapa 11).
5. Capturas desktop e mobile, relatório de CTAs e homologação (Etapa 12). Publicação só com seu OK explícito.

## 6. Não testado ainda

Aparência (capturas), desempenho, acessibilidade, indexação, envio real de WhatsApp. Imagens novas (hero residencial e industrial, vistoria) dependem de geração ou acervo; imagens de IA levam o rótulo "EXEMPLO ILUSTRATIVO".
