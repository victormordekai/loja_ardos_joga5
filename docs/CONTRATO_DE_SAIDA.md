# Contrato de Saída — Loja Cine Joga 5 · Torneio 2027 × ARDOS

Kit ENGENHAR UI/UX COM IA (pacote de 24/11/2026, ferramenta do ARBITRO-IA) · projeto pequeno: etapas condensadas, diagnóstico mantido
Data-base: 16/12/2026 · Situação: **PROPOSTO, aguardando "de acordo" de Rafael ou Victor**

Marcação: **[F]** fato dito ou documentado · **[I]** inferência · **[H]** hipótese a validar.

## 1. Pedido

- Site no estilo da Loja Everest × ARDOS para um novo cliente, o Joga 5; tema deste ano: cinema [F].
- Cada escudo enviado é um jogo de camisa (14 times) [F].
- `index.html` de abertura com o carrossel girando, com o mesmo efeito do `loja_ardos_beta`, um item por time [F].
- Clicar no time leva a "Monte sua grade do time [nome]", no estilo do "Monte seu pedido" da Loja Everest; o escudo é herdado numa section superior com o nome à esquerda e o escudo à direita, para a grade não perder a configuração do site [F].
- Repositório: `victormordekai/loja_ardos_joga5` [F]. O símbolo do Joga 5 veio junto dos escudos [F].

## 2. Diagnóstico

| Dimensão | Leitura |
|---|---|
| Problema | Cada time precisa enviar a grade do seu jogo de camisa sem misturar com a de outro time [I] |
| Público | Organizador ou capitão de cada time, no celular, com a lista de atletas em mãos [H] |
| Jornada | Escolher o time → tocar nos tamanhos → completar nome, número e posição → carrinho → pagamento por time ou por atleta [F/I] |
| Conteúdo | 14 escudos (PNG com fundo transparente), arte do torneio em 4 versões (banner, logo em fundo claro, banner com mascote, quadra vazia) [F] |
| Viabilidade | Site estático, sem rede, igual à Loja Everest; nada de servidor nesta versão [F] |
| Quem mantém | Departamento CORE ARDOS; times e textos em `times.js` e `tools/fontes/` [I] |

Decisões tomadas para avançar (todas mudam com uma palavra):
- **Sem página de compra coletiva** (Evitar): a página do time já é a grade do time inteiro; duas entradas para a mesma coisa confundiriam.
- **Pedido do time no carrinho como `coletivo` de uma equipe**: assim o carrinho oferece "um pagamento para o time" ou "um para cada atleta", regra que já existia na Loja Everest.
- **Escudo também na galeria** do jogo de camisa, no lugar da foto do produto, até chegarem os mockups do jogo; os outros 3 espaços mostram "Foto em breve".
- **Campos por atleta**: tamanho, nome, número e posição (linha, goleiro, comissão técnica, outro). Sem calção e sem variante até a composição do jogo ser confirmada.
- **Preço "a definir"**: nenhum valor inventado; o carrinho só calcula com a simulação ligada (R$ 100,00 fictício, rótulo de teste).

## 3. Riscos

| # | Risco | Classificação | O que fazer |
|---|---|---|---|
| R1 | **Propriedade intelectual dos escudos.** Vários escudos reproduzem rostos de atores reais (Corleone's Calcio, Miyagi Antlers, Shelby City), símbolos de filmes e séries (insígnia rebelde e sabres de luz, lobo da casa Stark, máscara de Dalí, chapéu do Chaves, "DMC", "R/T") e a forma de escudos de clubes reais (Manchester United, Manchester City, Juventus, LA Galaxy, Atlético de Madrid, Kashima Antlers, Chivas, Racing, Deportivo La Coruña). Publicar a loja e **produzir e vender** as camisas é uso comercial pela ARDOS, que pode responder junto com o cliente. | **Essencial** | Decisão nomeada de Rafael ou Victor antes de publicar ou produzir: aceitar o risco com termo de responsabilidade do cliente, pedir ao cliente versões sem rostos reais e sem formas de escudos de clubes, ou consultar o jurídico. O site está privado e com `noindex`. |
| R2 | Cores do Joga 5 sem manual: os HEX foram amostrados da arte em JPEG | Recomendado | Aprovação do cliente (pendência 5) |
| R3 | Nome e número de atleta são dado pessoal; o torneio pode ter atletas menores de 18 anos | Recomendado | Confirmar a faixa etária; se houver menores, incluir a autorização do responsável, como no `loja_ardos_beta` |
| R4 | Repositório privado: o GitHub Pages pode depender do plano da conta | Opcional | Decidir onde publicar (ver a hospedagem Cloudflare do `loja_ardos_beta`) |

## 4. Escopo

| Agora (v0.1.0 teste) | Depois | Fora |
|---|---|---|
| Abertura, carrossel dos times, lista de times, página "Monte sua grade do time", carrinho com divisão, privacidade, medidas | Preço, composição do jogo, mockups das camisas, entrega, checkout real (backend da Loja ARDOS, Mercado Pago), envio da grade ao Champions/Extrator | Área do time com login; placar ou tabela do torneio |

## 5. Pendências

| # | Pendência | Responsável | Prazo |
|---|---|---|---|
| 1 | Decisão sobre R1 (escudos com IP de terceiros) | Rafael ou Victor | antes de publicar ou produzir |
| 2 | Composição do jogo de camisa (camisa, calção, meião, goleiro) e campos de personalização | Comercial + Design + cliente | a definir |
| 3 | Preço por camisa ou por jogo e quantidade mínima por time | Comercial / Diretoria | a definir |
| 4 | Forma, local e data de entrega | Comercial + organização do torneio | a definir |
| 5 | Aprovação das cores derivadas da arte e da fonte do título | Cliente | a definir |
| 6 | Confirmar a regra de 3 links por cobrança para este cliente (herdada da Loja Everest) | Diretoria | a definir |
| 7 | Canais oficiais do Joga 5 (site, Instagram) para o topo e o rodapé | Cliente | a definir |
| 8 | Mockups do jogo de camisa de cada time | Design | a definir |
| 9 | Faixa etária dos atletas (R3) | Comercial + cliente | a definir |
| 10 | Domínio e hospedagem | Diretoria | a definir |

## 6. Evidência desta versão

v0.2.0 (16/12/2026): saem as ondas do hero e do rodapé herdadas da Loja Everest; entre as seções entra uma película de filme antigo (roda devagar; parada com "reduzir movimento") e o rodapé abre com uma faixa de calçada da fama. A linha vermelha e dourada no alto das seções escuras já faz o papel do tapete vermelho.


- `tests/teste_navegador.py`: 57/57 verificações no Chromium (Playwright) a 390, 820 e 1440 px: carrossel (14 times, passa sozinho, para com o ponteiro, seta, ampliação 1,12×, para com "reduzir movimento"), clique leva à grade do time com o mesmo escudo, grade (contador, caixa alta, posição), carrinho (por time e por atleta, divisão em 3 links, JSON do pedido de teste), time inexistente, sem rolagem horizontal e sem erro de console.
- `tests/divisao.test.js`: 8/8.
- Checklist estático do kit (`audit_checklist_corrigido.py`): DOCTYPE, `lang`, viewport, `main`, `h1`, link de salto e `alt` em todas as imagens nas 5 páginas; `prefers-reduced-motion` nos CSS.
- Não testado: Safari/iOS, Firefox, leitor de tela real, celular físico. Classificação proposta: E3 (teste em navegador simulado). Não homologado.

## 7. Aprovação

- Homologação segue com decisão nomeada de Rafael ou Victor, com data e evidência, de quem não executou a entrega.
