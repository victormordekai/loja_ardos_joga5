/* TIMES DO CINE JOGA 5 · TORNEIO 2027 — um registro por time (cada time é um jogo de camisa)
 * Escudos: arquivos enviados pela organização em 16/12/2026, em assets/img/escudos/<slug>.webp
 * (recortados na borda transparente e convertidos para WebP; o desenho não foi alterado).
 * A ordem da lista é a ordem do carrossel da página inicial.
 *
 * Campos (os mesmos do catálogo da Loja Everest, para o grade_ardos funcionar sem mudança):
 *   situacao  'disponivel' | 'em-desenvolvimento' | 'indisponivel' (ver config.js)
 *   precoCentavos null = "Preço a definir" (PENDENTE); o carrinho oferece a simulação com valor fictício
 *   campos    o que o atleta informa por camisa (tamanho, nome, número, posição)
 *   personalizacaoConfirmada=false: campos e composição do jogo são proposta; confirmar com o Design e o cliente.
 * Para trocar o escudo de um time: substituir o arquivo com o mesmo nome.
 * Para pôr a foto do jogo de camisa: incluir em "fotos" { src: 'jogos/<arquivo>.webp', alt } (pasta assets/img/jogos/).
 */
window.LOJA = window.LOJA || {};
window.LOJA.categorias = Object.freeze({ jogos: 'Jogo de camisa' });

(function () {
  'use strict';
  function time(slug, nome, ref) {
    return Object.freeze({
      slug, ref,
      time: nome,
      nome: 'Jogo de camisa · ' + nome,
      categoria: 'jogos',
      resumo: 'Jogo de camisa do time ' + nome + ' no Cine Joga 5 · Torneio 2027.',
      descricao: 'Camisas de jogo do ' + nome + ', personalizadas com nome e número de cada atleta. A arte segue o escudo e as cores do time.',
      composicao: ['Camisa de jogo com o escudo do time', 'Composição do jogo (calção, meião, goleiro): a confirmar'],
      imagem: { src: 'escudos/' + slug + '.webp', tipo: 'escudo', fundo: 'escuro', alt: 'Escudo do ' + nome + '.' },
      situacao: 'disponivel',
      fotos: [],
      precoCentavos: null,          // PENDENTE: preço do jogo de camisa
      precoTeste: false,
      campos: ['tamanho', 'nome', 'numero', 'posicao'],
      rotuloTamanho: 'Camisa',
      variantes: ['PADRÃO DA ARTE'],
      personalizacaoConfirmada: false
    });
  }

  window.LOJA.produtos = Object.freeze([
  time("delorean-fc", "DeLorean FC", 'J5-01'),
  time("dinamo-t-rex", "Dínamo T-Rex FC", 'J5-02'),
  time("deportivo-bella-ciao", "Deportivo Bella Ciao FC", 'J5-03'),
  time("corleones-calcio", "Corleone's Calcio", 'J5-04'),
  time("bel-air-galaxy", "Bel-Air Galaxy FC", 'J5-05'),
  time("pede-pra-sair", "Pede pra Sair FC", 'J5-06'),
  time("athletic-skywalker", "Athletic Skywalker", 'J5-07'),
  time("miyagi-antlers", "Miyagi Antlers", 'J5-08'),
  time("winterfell-united", "Winterfell United", 'J5-09'),
  time("heisenberg-fc", "Heisenberg FC", 'J5-10'),
  time("agostinho-carrara", "Sport Club Agostinho Carrara", 'J5-11'),
  time("racing-de-toretto", "Racing de Toretto", 'J5-12'),
  time("chivas-del-ocho", "Chivas del Ocho FC", 'J5-13'),
  time("shelby-city", "Shelby City", 'J5-14')
  ]);
  window.LOJA.times = window.LOJA.produtos;
})();
