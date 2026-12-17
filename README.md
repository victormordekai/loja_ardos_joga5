# Loja Cine Joga 5 · Torneio 2027 × ARDOS · v0.3.0 (teste)

Loja dos jogos de camisa dos times do **Cine Joga 5 · Torneio 2027** (tema cinema), produzidos e vendidos pela ARDOS.
**Versão de teste:** nada é enviado nem cobrado. Preço, composição do jogo e forma de entrega ainda não estão definidos.

Base: a Loja oficial Colégio Everest × ARDOS v0.6.2 (mesma diagramação, mesmo componente `grade_ardos`, mesmo carrinho com divisão em até 3 links).
Carrossel dos times: o motor do carrossel "Mais vendidos" do `loja_ardos_beta` (Beta 001.30).

## Como funciona
| Página | Para quê |
|---|---|
| `index.html` | Abertura, hero com a arte do torneio e o carrossel dos 14 times (gira sozinho, « », dedo, ampliação no hover), lista de todos os times, como funciona e dúvidas |
| `pages/time.html#<slug>` | **Monte sua grade do time [nome]**: section superior com o nome do time à esquerda e o escudo (o mesmo do carrossel) à direita; abaixo, o `grade_ardos` igual ao da Loja Everest (galeria, tamanhos clicáveis, lista por atleta, tabela de medidas) |
| `pages/carrinho.html` | Revisão do jogo de camisa do time, quem responde pelo pedido e pagamento: um para o time ou um por atleta, cada um em até 3 links |
| `pages/privacidade.html` | Dados pessoais (texto de trabalho) |
| `pages/tabela_de_medidas.html` | Tabelas de medidas ARDOS (as mesmas da Loja Everest) |
| `pages/times/<slug>.html` | Link de compartilhamento de cada time: mostra o cartão do time no WhatsApp e nas redes e abre a grade dele |

**Cartões de compartilhamento:** todas as páginas têm Open Graph e cartão do X (`summary_large_image`) com a arte do torneio (1200 × 630). Cada time tem cartão próprio (`assets/img/compartilhar/times/<slug>.jpg`, escudo + "Monte sua grade do time"), servido pelo link `pages/times/<slug>.html`, porque as redes não leem o que vem depois do "#". O botão "Compartilhar com o time", na página do time, usa esse link.

Não há página de compra coletiva: a página do time já é a grade coletiva (uma linha por atleta).

## Como rodar
Abra `index.html` no navegador, ou sirva a pasta:
```
python3 -m http.server 8000
```

## Onde mexer
| Quero mudar | Arquivo |
|---|---|
| Times (nome, ordem do carrossel, preço, campos) | `assets/js/dados/times.js` |
| Escudo de um time | `assets/img/escudos/<slug>.webp` (mesmo nome) |
| Foto do jogo de camisa | `fotos` do time em `times.js` (arquivos em `assets/img/jogos/`) |
| Ritmo do carrossel | `carrossel` em `assets/js/config.js` (hoje 1, 3, 2, 1 times a cada 3 s, como no `loja_ardos_beta`) |
| Tamanhos, posições, contatos, divisão do pagamento, rascunho | `assets/js/config.js` |
| Cores e fontes | `assets/css/tokens.css` (cada valor diz a origem) |
| Divisas entre seções (película de filme; calçada da fama no rodapé) | `assets/css/loja.css`, bloco "Divisas entre seções"; no HTML, `<div class="divisa divisa--pelicula">` |
| Cabeçalho, rodapé, versão | `tools/parciais/` e depois `python3 tools/montar_paginas.py` |
| Texto das páginas | `tools/fontes/` e depois `python3 tools/montar_paginas.py` |
| Cartões dos times (depois de mudar nome ou escudo) | `python3 tools/gerar_cartoes.py` e depois `python3 tools/montar_paginas.py` |

Não edite `index.html` e `pages/*.html` direto: eles são gerados.

## Design system: grade_ardos · v1.3.0
Detalhes em `docs/DESIGN_SYSTEM_GRADE_ARDOS.md`. A v1.3.0 (desta loja) só faz a dica dos tamanhos citar o título da seção da página e tira a posição fixa "NÃO SE APLICA"; com a configuração da Loja Everest, o comportamento é o mesmo.

## Testes
```
node --test tests/divisao.test.js                                  # regras de divisão do pagamento
python3 tests/teste_navegador.py http://127.0.0.1:8000/ capturas/   # fluxos no navegador (Playwright + Chromium)
```

## Decisões e pendências
- `docs/CONTRATO_DE_SAIDA.md` — diagnóstico, escopo, riscos e pendências desta loja.
- `docs/ADR-001_TIPO_DE_PRODUTO_E_STACK.md` e `docs/ADR-002_PAGAMENTO_DIVIDIDO.md` — herdados da Loja Everest.

## Segurança e dados
- Site estático: tudo aqui é público quando publicado. Nenhuma chave, senha ou endereço interno.
- Política de conteúdo (CSP) com `connect-src 'none'` e `form-action 'none'`: nada sai do navegador.
- O carrinho e os preenchimentos ficam só no navegador de quem compra, por até 72 horas, com botão "Apagar dados salvos".
- Dado digitado entra na tela só por `textContent`/`value`.

## Direitos
A marca e os escudos do Cine Joga 5 foram fornecidos pela organização do torneio. Vários escudos fazem referência a filmes, séries, atores e clubes de terceiros: ver o risco R1 em `docs/CONTRATO_DE_SAIDA.md` antes de publicar ou produzir.
Licença: **nenhum direito concedido** (ver `LICENSE`). © 2026 ARDOS – Rayfeel Ind. e Com. de Confecções EIRELI. O repositório está público só para o cliente validar o site.

Vestimos Identidades. Entregamos Confiança.
