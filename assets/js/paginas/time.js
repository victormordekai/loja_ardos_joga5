/* PÁGINA DO TIME — "Monte sua grade do time [nome]"
 * Lê o time do endereço (time.html#<slug>, ou ?t=<slug>), mostra a section superior com o nome
 * e o escudo (o mesmo do carrossel da página inicial) e monta o grade_ardos sem mudar a configuração
 * da Loja Everest: galeria, tamanhos, lista por atleta, tabela de medidas e rascunho.
 * Ao ir para o carrinho, a grade entra como pedido do time (tipo 'coletivo', uma equipe),
 * para o carrinho oferecer "um pagamento para o time" ou "um para cada atleta".
 */
(function () {
  'use strict';
  const LOJA = window.LOJA;
  const { el, $ } = LOJA;

  const slug = decodeURIComponent(location.hash.slice(1)) || new URLSearchParams(location.search).get('t') || '';
  const time = LOJA.produtoPorSlug(slug);
  // O endereço guarda o time (#<slug>). Âncoras da própria página (pular para o conteúdo, ir para a grade)
  // rolam e focam sem trocar o endereço; trocar para o slug de outro time recarrega a página.
  window.addEventListener('hashchange', () => { const h = decodeURIComponent(location.hash.slice(1)); if (LOJA.produtoPorSlug(h)) location.reload(); });
  document.addEventListener('click', ev => {
    const a = ev.target.closest('a[href^="#"]'); if (!a) return;
    const id = decodeURIComponent(a.getAttribute('href').slice(1));
    if (LOJA.produtoPorSlug(id)) return;
    const alvo = document.getElementById(id); if (!alvo) return;
    ev.preventDefault();
    alvo.scrollIntoView({ behavior: LOJA.reduzirMovimento() ? 'auto' : 'smooth', block: 'start' });
    if (!alvo.hasAttribute('tabindex')) alvo.setAttribute('tabindex', '-1');
    alvo.focus({ preventScroll: true });
  });
  if (!time) { $('[data-nao-encontrado]').hidden = false; document.title = 'Time não encontrado · Cine Joga 5 × ARDOS'; return; }

  // ---------- Section superior: nome à esquerda, escudo à direita ----------
  const topo = $('[data-time-topo]');
  topo.hidden = false;
  $('[data-time-topo-divisa]').hidden = false;   // película abaixo da section do time
  if (!LOJA.reduzirMovimento()) topo.classList.add('time-topo--anima');
  document.title = `Monte sua grade · ${time.time} · Cine Joga 5 × ARDOS`;
  $('[data-trilha-atual]').textContent = time.time;
  $('[data-time-nome]').textContent = time.time;
  const escudo = $('[data-time-escudo]');
  escudo.src = LOJA.imagemProduto(time);
  escudo.alt = time.imagem.alt;

  // ---------- Compartilhar com o time ----------
  // Usa a página curta pages/times/<slug>.html: é ela que mostra o cartão do time no WhatsApp e nas redes.
  const linkTime = new URL(`times/${encodeURIComponent(time.slug)}.html`, location.href).href;
  const aviso = $('[data-compartilhar-aviso]');
  $('[data-compartilhar]').addEventListener('click', async () => {
    const dados = { title: `Monte sua grade do time ${time.time} · Cine Joga 5`, text: `Jogo de camisa do ${time.time} no Cine Joga 5: monte a sua grade.`, url: linkTime };
    if (navigator.share) {
      try { await navigator.share(dados); return; } catch (e) { if (e && e.name === 'AbortError') return; }
    }
    try { await navigator.clipboard.writeText(linkTime); aviso.textContent = 'Link copiado. Cole no grupo do time.'; }
    catch (e) { aviso.textContent = ''; aviso.append('Copie o link: ', el('a', { href: linkTime, text: linkTime })); }
  });

  // ---------- Jogo de camisa ----------
  $('[data-produto]').hidden = false;
  $('[data-titulo-grade]').textContent = `Monte sua grade do time ${time.time}`;   // antes do grade_ardos: a dica cita este título
  $('[data-ref]').textContent = `REF ${time.ref} · ${LOJA.categorias[time.categoria]}`;
  $('[data-nome]').textContent = time.nome;
  $('[data-descricao]').textContent = time.descricao;
  time.composicao.forEach(c => $('[data-composicao]').append(el('li', { text: c })));
  LOJA.gradeArdos.galeria.montar(time);
  $('[data-foto-aviso]').textContent = time.imagem.tipo === 'escudo'
    ? 'Escudo do time. A arte do jogo de camisa entra aqui quando for aprovada.'
    : 'Imagem ilustrativa. A produção segue a arte aprovada.';
  const preco = $('[data-preco]');
  preco.textContent = LOJA.textoPreco(time) + (Number.isInteger(time.precoCentavos) ? ' por camisa' : '');
  if (!Number.isInteger(time.precoCentavos) || time.precoTeste) preco.classList.add('preco--pendente');
  const M = LOJA.config.mensagens; const situacao = $('[data-situacao]');
  if (time.situacao === 'em-desenvolvimento') { situacao.hidden = false; situacao.textContent = `${M.emDesenvolvimento}. ${M.emDesenvolvimentoDetalhe}` + (LOJA.podeVender(time) ? ' Nesta versão de teste, você já pode montar a grade.' : ''); }
  if (time.situacao === 'indisponivel') { situacao.hidden = false; situacao.textContent = M.indisponivel + '.'; }
  if (!LOJA.podeVender(time)) { $('[data-montar]').hidden = true; }
  $('[data-aviso-personalizacao]').hidden = time.personalizacaoConfirmada;

  // grade_ardos · tabela de medidas (painel) e grade do pedido (tamanhos + lista por atleta)
  LOJA.gradeArdos.medidas.ligarHud();
  const grade = LOJA.gradeArdos.pedido.montar(time);

  // ---------- Carrinho (fora do grade_ardos: regra de compra da loja) ----------
  const erros = $('[data-erros]');
  const sucesso = $('[data-sucesso]');
  $('[data-colocar]').addEventListener('click', () => {
    const { lista, mensagens } = grade.validar();
    if (mensagens.length) { erros.textContent = mensagens.join('\n'); sucesso.textContent = ''; return; }
    LOJA.carrinho.adicionar({ tipo: 'coletivo', equipes: [{ nome: time.time, slug: time.slug, atletas: lista }] });
    grade.recomecar();
    sucesso.textContent = '';
    sucesso.append(`${lista.length} ${lista.length === 1 ? 'camisa do ' : 'camisas do '}${time.time} no carrinho. `,
      el('a', { href: 'carrinho.html', text: 'Ir para o carrinho' }));
    sucesso.setAttribute('tabindex', '-1'); sucesso.focus();
  });
})();
