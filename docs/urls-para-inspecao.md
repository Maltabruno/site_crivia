# URLs para testar na Inspeção de URL (Search Console)

Teste uma a uma em **Inspeção de URL** e use **Testar URL ativo** e depois **Solicitar indexação** (a cota diária é pequena: comece pelas 3 primeiras). Resultado esperado por linha na última coluna.

| # | URL | O que é | Esperado |
|---|---|---|---|
| 1 | https://www.criviaengenharia.com.br/ | Página inicial | Indexável, canonical = ela mesma |
| 2 | https://www.criviaengenharia.com.br/servicos/ | Lista dos 21 serviços | Indexável |
| 3 | https://www.criviaengenharia.com.br/sitemap.xml | Sitemap (enviar em Sitemaps) | Lido com 25 URLs |
| 4 | https://www.criviaengenharia.com.br/servicos/viabilidade-e-implantacao-do-terreno.html | 01 · Viabilidade e implantação do terreno | Indexável, canonical = ela mesma |
| 5 | https://www.criviaengenharia.com.br/servicos/diagnostico-ambiental-e-cartografico.html | 02 · Diagnóstico ambiental e cartográfico | Indexável, canonical = ela mesma |
| 6 | https://www.criviaengenharia.com.br/servicos/conferencia-do-modelo-3d-da-obra.html | 03 · Conferência do modelo 3D da obra | Indexável, canonical = ela mesma |
| 7 | https://www.criviaengenharia.com.br/servicos/fiscalizacao-360.html | 04 · Fiscalização 360° | Indexável, canonical = ela mesma |
| 8 | https://www.criviaengenharia.com.br/servicos/equalizacao-de-propostas-e-pleitos.html | 05 · Equalização de propostas e pleitos | Indexável, canonical = ela mesma |
| 9 | https://www.criviaengenharia.com.br/servicos/inspecao-estrutural.html | 06 · Inspeção estrutural | Indexável, canonical = ela mesma |
| 10 | https://www.criviaengenharia.com.br/servicos/custo-para-concluir-a-obra.html | 07 · Custo para concluir a obra | Indexável, canonical = ela mesma |
| 11 | https://www.criviaengenharia.com.br/servicos/triagem-tecnica-para-compra-de-ativos.html | 08 · Triagem técnica para compra de ativos | Indexável, canonical = ela mesma |
| 12 | https://www.criviaengenharia.com.br/servicos/conferencia-de-notas-fiscais-e-medicao.html | 09 · Conferência de notas fiscais e medição | Indexável, canonical = ela mesma |
| 13 | https://www.criviaengenharia.com.br/servicos/analise-tecnica-de-licitacoes.html | 10 · Análise técnica de licitações | Indexável, canonical = ela mesma |
| 14 | https://www.criviaengenharia.com.br/servicos/gemeo-digital-leve.html | 11 · Gêmeo digital leve | Indexável, canonical = ela mesma |
| 15 | https://www.criviaengenharia.com.br/servicos/carbono-incorporado-e-custo.html | 12 · Carbono incorporado e custo | Indexável, canonical = ela mesma |
| 16 | https://www.criviaengenharia.com.br/servicos/desempenho-e-requisitos.html | 13 · Desempenho e requisitos | Indexável, canonical = ela mesma |
| 17 | https://www.criviaengenharia.com.br/servicos/organizacao-da-entrega-documental.html | 14 · Organização da entrega documental | Indexável, canonical = ela mesma |
| 18 | https://www.criviaengenharia.com.br/servicos/manutencao-e-registros-de-garantias.html | 15 · Manutenção e registros de garantias | Indexável, canonical = ela mesma |
| 19 | https://www.criviaengenharia.com.br/servicos/documentacao-e-interfaces-de-obras-e-reformas.html | 16 · Documentação e interfaces de obras e reformas | Indexável, canonical = ela mesma |
| 20 | https://www.criviaengenharia.com.br/servicos/adequacoes-de-redes-e-ativos.html | 17 · Adequações de redes e ativos | Indexável, canonical = ela mesma |
| 21 | https://www.criviaengenharia.com.br/servicos/raio-x-de-propostas-e-orcamentos.html | 18 · Raio-X de Propostas e Orçamentos | Indexável, canonical = ela mesma |
| 22 | https://www.criviaengenharia.com.br/servicos/diagnostico-sentinela.html | 19 · Diagnóstico Sentinela | Indexável, canonical = ela mesma |
| 23 | https://www.criviaengenharia.com.br/servicos/planejamento-e-medicao.html | 20 · Planejamento e Medição | Indexável, canonical = ela mesma |
| 24 | https://www.criviaengenharia.com.br/servicos/visualizacao-e-comunicacao-tecnica.html | 21 · Visualização e comunicação técnica | Indexável, canonical = ela mesma |
| 25 | https://www.criviaengenharia.com.br/experiencias/ampliacao-industrial-linhares.html | Caso de experiência | Indexável, canonical = ela mesma |
| 26 | https://www.criviaengenharia.com.br/experiencias/planejamento-controle-tres-lagoas.html | Caso de experiência | Indexável, canonical = ela mesma |
| 27 | https://www.criviaengenharia.com.br/aviso-privacidade.html | Aviso de privacidade | **Excluída por noindex** (intencional) |
| 28 | https://www.criviaengenharia.com.br/robots.txt | robots.txt | Acessível, sem bloqueio |
| 29 | https://www.criviaengenharia.com.br/esta-pagina-nao-existe-teste | Teste de 404 | Deve responder **404** (não 200) |
| 30 | http://criviaengenharia.com.br/ | Sem https e sem www | 1 redirecionamento 301 até https://www... (sem cadeia) |
| 31 | https://criviaengenharia.com.br/ | Sem www | 1 redirecionamento 301 até https://www... |

Se a Inspeção disser "URL não está no Google" na home, veja o motivo exato (Rastreada e não indexada, Bloqueada, Ação manual, Servidor) e me envie a captura.
