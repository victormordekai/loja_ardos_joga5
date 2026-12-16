/* PÁGINA INICIAL — hero do Cine Joga 5 e carrossel dos times
 *
 * Carrossel: o mesmo motor do carrossel "Mais vendidos" do loja_ardos_beta (assets/js/colecao.js e
 * assets/js/telas.js, Beta 001.30), portado para os scripts desta loja:
 *   - roda sem fim: os itens saem de um lado e voltam do outro (rotação dos itens do trilho);
 *   - sozinho, passa 1, 3, 2 e 1 times (e repete), parando 3 s em cada passagem (config.carrossel);
 *   - « » e o dedo passam de 1 em 1; o item amplia 1,12× com o mouse, o foco ou o dedo;
 *   - para com o ponteiro, o foco, a aba escondida, fora da tela ou "reduzir movimento".
 * Clicar no escudo abre "Monte sua grade do time" (pages/time.html#<slug>).
 */
(function () {
  'use strict';
  const LOJA = window.LOJA;
  const { el, $ } = LOJA;
  const raiz = window;

  // ---------- HERO (as mesmas animações de entrada e pulso da Loja Everest) ----------
  const hero = $('.hero');
  const semMovimento = LOJA.reduzirMovimento();
  function animarHero(modo) {
    if (!hero || semMovimento) return;
    hero.classList.remove('hero--anima', 'hero--pulso'); void hero.offsetWidth;
    hero.classList.add(modo === 'entrada' ? 'hero--anima' : 'hero--pulso');
  }
  if (hero) {
    raiz.setTimeout(() => animarHero('entrada'), document.documentElement.classList.contains('com-abertura') ? 1400 : 0);
    if ('IntersectionObserver' in raiz) {
      let saiu = false;
      new IntersectionObserver(([e]) => {
        if (e.intersectionRatio < 0.15) saiu = true;
        else if (e.intersectionRatio >= 0.6 && saiu) { saiu = false; animarHero('pulso'); }
      }, { threshold: [0, 0.15, 0.6] }).observe(hero);
    }
    const linkHero = $('[data-hero-link]');
    if (linkHero) linkHero.addEventListener('click', ev => {
      ev.preventDefault();
      animarHero('pulso');
      raiz.setTimeout(() => {
        $('#times').scrollIntoView({ behavior: semMovimento ? 'auto' : 'smooth' });
        history.replaceState(null, '', '#times');
        $('#times-titulo').focus({ preventScroll: true });
      }, semMovimento ? 0 : 600);
    });
  }

  // ---------- MOTOR DOS CARROSSÉIS (porte de colecao.js · motor e arrastar) ----------
  function reduzMov() {
    try { return raiz.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) { return true; }
  }
  /* opcoes: { regiao, trilho, larguraItem(), compasso: [passos…], pausaMs, duracaoMs(passos) } */
  function motor(o) {
    let ocupado = false, timer = null, indice = 0;
    const pausadoPor = { ponteiro: false, foco: false, tela: false };
    const duracao = n => (o.duracaoMs ? o.duracaoMs(n) : 450 + 180 * n);
    function girar(dir, passos, aoFim) {
      passos = passos || 1;
      if (ocupado || !o.trilho.children.length) return;
      const w = o.larguraItem();
      if (reduzMov() || !w) {
        for (let i = 0; i < passos; i++) {
          if (dir > 0) o.trilho.appendChild(o.trilho.firstElementChild);
          else o.trilho.insertBefore(o.trilho.lastElementChild, o.trilho.firstElementChild);
        }
        if (aoFim) aoFim();
        return;
      }
      ocupado = true;
      const ms = duracao(passos), curva = 'transform ' + ms + 'ms cubic-bezier(.22, .8, .2, 1)';
      if (dir > 0) {
        o.trilho.style.transition = curva;
        o.trilho.style.transform = 'translateX(' + (-passos * w) + 'px)';
        raiz.setTimeout(() => {
          o.trilho.style.transition = 'none';
          for (let k = 0; k < passos; k++) o.trilho.appendChild(o.trilho.firstElementChild);
          o.trilho.style.transform = 'translateX(0)';
          ocupado = false;
          if (aoFim) aoFim();
        }, ms + 10);
      } else {
        o.trilho.style.transition = 'none';
        for (let i = 0; i < passos; i++) o.trilho.insertBefore(o.trilho.lastElementChild, o.trilho.firstElementChild);
        o.trilho.style.transform = 'translateX(' + (-passos * w) + 'px)';
        void o.trilho.offsetWidth;   // aplica a posição antes de animar
        o.trilho.style.transition = curva;
        o.trilho.style.transform = 'translateX(0)';
        raiz.setTimeout(() => { o.trilho.style.transition = 'none'; ocupado = false; if (aoFim) aoFim(); }, ms + 10);
      }
    }
    const parado = () => pausadoPor.ponteiro || pausadoPor.foco || pausadoPor.tela || document.hidden || reduzMov();
    function agendar() {
      raiz.clearTimeout(timer);
      if (!o.compasso || !o.compasso.length) return;
      timer = raiz.setTimeout(function passo() {
        if (!o.regiao.isConnected) return;
        if (parado()) { timer = raiz.setTimeout(passo, 600); return; }
        const n = o.compasso[indice % o.compasso.length];
        indice++;
        girar(1, n, agendar);
      }, o.pausaMs);
    }
    o.regiao.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') pausadoPor.ponteiro = true; });
    o.regiao.addEventListener('pointerleave', () => { pausadoPor.ponteiro = false; });
    o.regiao.addEventListener('focusin', () => { pausadoPor.foco = true; });
    o.regiao.addEventListener('focusout', e => { if (!o.regiao.contains(e.relatedTarget)) pausadoPor.foco = false; });
    if ('IntersectionObserver' in raiz) {
      new IntersectionObserver(ent => { pausadoPor.tela = !ent[0].isIntersecting; }, { threshold: 0.2 }).observe(o.regiao);
    }
    agendar();
    return { girar };
  }
  // Dedo: arrastar para o lado gira 1 item; o clique que encerra um arraste não abre o time.
  function arrastar(trilho, girar) {
    let x0 = null, arrastou = false;
    trilho.addEventListener('pointerdown', e => { if (e.pointerType === 'mouse') return; x0 = e.clientX; arrastou = false; });
    trilho.addEventListener('pointermove', e => {
      if (x0 === null) return;
      if (Math.abs(e.clientX - x0) > 40) { arrastou = true; girar(e.clientX < x0 ? 1 : -1, 1); x0 = null; }
    });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => trilho.addEventListener(t, () => { x0 = null; }));
    trilho.addEventListener('click', e => { if (arrastou) { e.preventDefault(); arrastou = false; } }, true);
  }

  // ---------- CARROSSEL DOS TIMES ----------
  const caixa = $('[data-carrossel-times]');
  const times = LOJA.times || LOJA.produtos;
  if (caixa && times.length) {
    function item(t, copia) {
      return el('li', { class: 'carrossel__item' + (copia ? ' carrossel__item--copia' : ''), 'data-time': t.slug, 'aria-hidden': copia ? 'true' : null },
        el('a', { class: 'carrossel__link', href: LOJA.paginaProduto(t), 'aria-label': `Montar a grade do time ${t.time}`, tabindex: copia ? '-1' : null },
          el('span', { class: 'carrossel__foto' },
            el('img', { src: LOJA.imagemProduto(t), alt: '', width: '320', height: '400', loading: copia ? 'lazy' : null, draggable: 'false', decoding: 'async' })),
          el('span', { class: 'carrossel__nome', 'aria-hidden': 'true' }, t.time, el('small', { text: 'Monte sua grade →' }))));
    }
    const trilho = el('ul', { class: 'carrossel__trilho' }, times.map(t => item(t, false)));
    const janela = el('div', { class: 'carrossel__janela' }, trilho);
    const ant = el('button', { type: 'button', class: 'carrossel__seta carrossel__seta--ant', text: '«', 'aria-label': 'Ver os times anteriores' });
    const prox = el('button', { type: 'button', class: 'carrossel__seta carrossel__seta--prox', text: '»', 'aria-label': 'Ver os próximos times' });
    const regiao = el('div', { class: 'carrossel', role: 'region', 'aria-roledescription': 'carrossel', 'aria-labelledby': 'times-titulo', 'data-carrossel': 'times' }, ant, janela, prox);

    const larguraItem = () => { const a = trilho.querySelector('.carrossel__item'); return a ? a.getBoundingClientRect().width + 2 : 0; };   // + linha de 2 px
    const visiveis = () => { const w = larguraItem(); return w ? Math.max(1, Math.floor(janela.clientWidth / w)) : 1; };
    // repete os times (cópias fora da leitura e do Tab) até sobrar uma volta inteira além da tela
    function completar() {
      trilho.querySelectorAll('.carrossel__item--copia').forEach(c => c.remove());
      const precisa = visiveis() * 2 + 1; let n = 0;
      while (trilho.children.length < precisa) { trilho.appendChild(item(times[n % times.length], true)); n++; }
    }
    const cfg = LOJA.config.carrossel;
    const m = motor({ regiao, trilho, larguraItem, compasso: cfg.compasso, pausaMs: cfg.pausaMs });
    ant.addEventListener('click', () => m.girar(-1, 1));
    prox.addEventListener('click', () => m.girar(1, 1));
    // Tab num item fora da tela: ele vira o primeiro visível
    trilho.addEventListener('focusin', e => {
      const li = e.target.closest('.carrossel__item'); if (!li) return;
      const r = li.getBoundingClientRect(), j = janela.getBoundingClientRect();
      if (r.left < j.left - 1 || r.right > j.right + 1) { while (trilho.firstElementChild !== li) trilho.appendChild(trilho.firstElementChild); janela.scrollLeft = 0; }
    });
    arrastar(trilho, (dir, n) => m.girar(dir, n));
    trilho.addEventListener('pointerdown', e => {
      if (e.pointerType === 'mouse') return;
      const li = e.target.closest('.carrossel__item'); if (li) li.classList.add('carrossel__item--ampliado');
    });
    const soltar = () => raiz.setTimeout(() => trilho.querySelectorAll('.carrossel__item--ampliado').forEach(li => li.classList.remove('carrossel__item--ampliado')), 350);
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => trilho.addEventListener(t, soltar));
    caixa.replaceWith(regiao);
    raiz.requestAnimationFrame(completar);
    raiz.addEventListener('resize', () => { if (regiao.isConnected) completar(); });
  }

  // ---------- TODOS OS TIMES (lista sem movimento) ----------
  const elenco = $('[data-elenco]');
  if (elenco) {
    times.forEach(t => elenco.append(el('li', {},
      el('a', { href: LOJA.paginaProduto(t) },
        el('img', { src: LOJA.imagemProduto(t), alt: '', width: '40', height: '40', loading: 'lazy' }),
        el('span', { text: t.time })))));
    const contagem = $('[data-contagem]');
    if (contagem) contagem.textContent = `${times.length} times no torneio. Escolha o seu e monte a grade.`;
  }
})();
