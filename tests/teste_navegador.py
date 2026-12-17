"""Testes de navegador da Loja Cine Joga 5 × ARDOS (Playwright + Chromium).

Uso (com o site servido na raiz do projeto):
    python3 -m http.server 8000
    python3 tests/teste_navegador.py http://127.0.0.1:8000/ [pasta_capturas]
"""
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000/"
CAPTURAS = Path(sys.argv[2]) if len(sys.argv) > 2 else None
falhas, total = [], 0


def checar(cond, nome):
    global total
    total += 1
    print(("OK   " if cond else "FALHA") + " " + nome)
    if not cond:
        falhas.append(nome)


with sync_playwright() as p:
    nav = p.chromium.launch()
    erros = []

    def nova(largura=1440, altura=900, reduzir=False):
        ctx = nav.new_context(viewport={"width": largura, "height": altura}, reduced_motion="reduce" if reduzir else "no-preference",
                              accept_downloads=True)
        pg = ctx.new_page()
        pg.on("console", lambda m: erros.append(f"{largura}: {m.text}") if m.type == "error" else None)
        pg.on("pageerror", lambda e: erros.append(f"{largura}: {e}"))
        return pg

    # ---------- Larguras: sem rolagem horizontal ----------
    for largura in (390, 820, 1440):
        pg = nova(largura)
        for rota in ("index.html", "pages/time.html#delorean-fc", "pages/carrinho.html", "pages/privacidade.html", "pages/tabela_de_medidas.html"):
            pg.goto(BASE + rota); pg.wait_for_timeout(2600 if rota == "index.html" else 500)
            sw = pg.evaluate("document.documentElement.scrollWidth")
            checar(sw <= largura, f"{largura}px · {rota}: sem rolagem horizontal ({sw})")
            if CAPTURAS:
                CAPTURAS.mkdir(parents=True, exist_ok=True)
                pg.screenshot(path=str(CAPTURAS / f"{largura}_{rota.replace('/', '_').replace('#', '_')}.png"), full_page=True)
        pg.context.close()

    # ---------- Página inicial: carrossel ----------
    pg = nova(1440)
    pg.goto(BASE + "index.html"); pg.wait_for_timeout(2500)
    checar(pg.locator(".carrossel__item:not(.carrossel__item--copia)").count() == 14, "carrossel com os 14 times")
    itens, precisa = pg.evaluate("""() => { const t = document.querySelector('.carrossel__trilho'), j = document.querySelector('.carrossel__janela');
      const w = t.firstElementChild.getBoundingClientRect().width + 2; return [t.children.length, Math.floor(j.clientWidth / w) * 2 + 1]; }""")
    checar(itens >= precisa, f"trilho com uma volta inteira além da tela ({itens} ≥ {precisa}; cópias só quando faltam times)")
    checar(pg.locator(".carrossel__item--copia a[tabindex='-1']").count() == pg.locator(".carrossel__item--copia").count(), "cópias fora do Tab")
    checar(pg.locator(".elenco a").count() == 14, "lista 'Todos os times' com 14 links")
    checar("14 times" in pg.inner_text("[data-contagem]"), "contagem de times")
    pg.mouse.move(5, 5)
    primeiro = pg.get_attribute(".carrossel__trilho > li:first-child", "data-time")
    pg.locator("#times").scroll_into_view_if_needed()
    pg.wait_for_timeout(4200)
    depois = pg.get_attribute(".carrossel__trilho > li:first-child", "data-time")
    checar(primeiro != depois, f"carrossel passa sozinho ({primeiro} → {depois})")
    pg.locator(".carrossel").hover(); pg.wait_for_timeout(1300)
    parado = pg.get_attribute(".carrossel__trilho > li:first-child", "data-time"); pg.wait_for_timeout(4500)
    checar(parado == pg.get_attribute(".carrossel__trilho > li:first-child", "data-time"), "carrossel para com o ponteiro em cima")
    antes = pg.get_attribute(".carrossel__trilho > li:first-child", "data-time")
    pg.click(".carrossel__seta--prox"); pg.wait_for_timeout(900)
    checar(antes != pg.get_attribute(".carrossel__trilho > li:first-child", "data-time"), "seta » passa um time")
    escala = pg.evaluate("getComputedStyle(document.querySelector('.carrossel__trilho > li:nth-child(2)')).transform")
    pg.hover(".carrossel__trilho > li:nth-child(2)"); pg.wait_for_timeout(500)
    escala2 = pg.evaluate("getComputedStyle(document.querySelector('.carrossel__trilho > li:nth-child(2)')).transform")
    checar(escala != escala2 and "1.12" in escala2, f"escudo amplia 1,12× no hover ({escala2})")
    alvo = pg.get_attribute(".carrossel__trilho > li:nth-child(2)", "data-time")
    src_carrossel = pg.get_attribute(".carrossel__trilho > li:nth-child(2) img", "src")
    pg.click(".carrossel__trilho > li:nth-child(2) a"); pg.wait_for_load_state(); pg.wait_for_timeout(600)
    checar(pg.url.endswith("pages/time.html#" + alvo), f"clique no escudo abre a grade do time ({alvo})")
    checar(Path(pg.get_attribute("[data-time-escudo]", "src")).name == Path(src_carrossel).name, "escudo do carrossel herdado na section superior")
    pg.context.close()

    # movimento reduzido: não passa sozinho e não há abertura
    pg = nova(1440, reduzir=True)
    pg.goto(BASE + "index.html"); pg.wait_for_timeout(300)
    checar(not pg.evaluate("document.documentElement.classList.contains('com-abertura')"), "reduzir movimento: sem abertura")
    a = pg.get_attribute(".carrossel__trilho > li:first-child", "data-time"); pg.mouse.move(5, 5); pg.wait_for_timeout(4200)
    checar(a == pg.get_attribute(".carrossel__trilho > li:first-child", "data-time"), "reduzir movimento: carrossel não passa sozinho")
    pg.context.close()

    # ---------- Página do time ----------
    pg = nova(1440)
    pg.goto(BASE + "pages/time.html#heisenberg-fc"); pg.wait_for_timeout(500)
    checar("Monte sua grade do time" in pg.inner_text("h1") and "Heisenberg FC" in pg.inner_text("h1"), "h1: Monte sua grade do time Heisenberg FC")
    checar(pg.inner_text("[data-titulo-grade]") == "Monte sua grade do time Heisenberg FC", "título da seção da grade com o nome do time")
    checar(pg.locator("h1:visible").count() == 1, "um único h1 visível")
    checar("Heisenberg FC" in pg.title(), "título da aba com o time")
    checar(pg.is_visible("[data-time-escudo]") and pg.get_attribute("[data-time-escudo]", "alt") == "Escudo do Heisenberg FC.", "escudo com texto alternativo")
    pg.hover('.tamanho-chip[data-valor="M"]'); pg.wait_for_timeout(200)
    checar("Monte sua grade do time Heisenberg FC" in pg.inner_text("#dica-tamanhos"), "dica dos tamanhos cita a seção da página")
    pg.click('.tamanho-chip[data-valor="M"]'); pg.click('.tamanho-chip[data-valor="M"]'); pg.click('.tamanho-chip[data-valor="10 INF"]')
    checar(pg.locator(".pessoa").count() == 3, "3 toques em tamanhos = 3 atletas na grade")
    checar(pg.inner_text('.tamanho-chip[data-valor="M"] .tamanho-chip__conta') == "2", "contador sobrescrito M²")
    checar(pg.input_value(".pessoa:nth-child(1) [name='posicao']") == "LINHA", "posição inicial LINHA")
    pg.click("[data-colocar]"); pg.wait_for_timeout(200)
    checar("informe o nome ou o número" not in pg.inner_text("[data-erros]"), "personalização ainda não confirmada: nome/número não obrigatórios")
    pg.context.close()

    pg = nova(1440)
    pg.goto(BASE + "pages/time.html#heisenberg-fc"); pg.wait_for_timeout(400)
    pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(400)
    pg.click('.tamanho-chip[data-valor="M"]'); pg.click('.tamanho-chip[data-valor="G"]')
    pg.fill(".pessoa:nth-child(1) [name='nome']", "walter"); pg.fill(".pessoa:nth-child(1) [name='numero']", "1")
    pg.fill(".pessoa:nth-child(2) [name='nome']", "jesse"); pg.fill(".pessoa:nth-child(2) [name='numero']", "2")
    pg.select_option(".pessoa:nth-child(2) [name='posicao']", "GOLEIRO")
    checar(pg.input_value(".pessoa:nth-child(1) [name='nome']") == "WALTER", "nome em caixa alta")
    pg.click("[data-colocar]"); pg.wait_for_timeout(300)
    checar("2 camisas do Heisenberg FC no carrinho" in pg.inner_text("[data-sucesso]"), "grade vai para o carrinho")
    checar(pg.inner_text("[data-contador]") == "2", "contador do carrinho = 2")
    # âncoras da página não perdem o time
    pg.click(".time-topo__trocar a[href='#montar']"); pg.wait_for_timeout(700)
    checar(pg.url.endswith("#heisenberg-fc"), "'Ir para a grade' rola sem trocar o endereço")
    pg.reload(); pg.wait_for_timeout(400)
    checar("Heisenberg FC" in pg.inner_text("h1"), "recarregar depois de 'Ir para a grade' mantém o time")

    # ---------- Carrinho ----------
    pg.goto(BASE + "pages/carrinho.html"); pg.wait_for_timeout(400)
    checar("Jogo de camisa · Heisenberg FC" in pg.inner_text("[data-itens]"), "carrinho mostra o jogo de camisa do time")
    checar(pg.is_visible("[data-modo]"), "carrinho oferece pagamento por time ou por atleta")
    checar(pg.is_visible("[data-sem-preco]"), "preço a definir: oferece simulação")
    pg.check("[data-simular]"); pg.wait_for_timeout(200)
    checar(pg.locator(".cobranca").count() == 1, "um pagamento para o time = 1 cobrança")
    pg.check("input[name='modo'][value='por-atleta']"); pg.wait_for_timeout(200)
    checar(pg.locator(".cobranca").count() == 2, "um pagamento por atleta = 2 cobranças")
    pg.select_option("#cob-0-n", "3"); pg.wait_for_timeout(100)
    checar("Divisão fecha" in pg.inner_text(".cobranca__estado"), "divisão em 3 links fecha")
    checar(pg.locator("#aluno, #turma, #unidade").count() == 0, "sem campos da escola (aluno, turma, unidade)")
    pg.click("[data-concluir]"); pg.wait_for_timeout(200)
    checar("Informe o nome de quem responde" in pg.inner_text("[data-erros]"), "exige quem responde pelo pedido")
    pg.fill("#responsavel", "Organizador Teste"); pg.fill("#email", "teste@exemplo.com"); pg.fill("#telefone", "(41) 99999-0000")
    pg.check("input[name='consentimento']")
    pg.click("[data-concluir]"); pg.wait_for_timeout(300)
    checar(pg.is_visible("[data-resultado]") and pg.locator(".link-demo").count() == 4, "pedido de teste: 3 links + 1 link")
    with pg.expect_download() as dl:
        pg.click("[data-baixar]")
    pedido = json.loads(Path(dl.value.path()).read_text(encoding="utf-8"))
    checar(pedido["schema"] == "joga5.ardos.loja.pedido.teste.v1", "JSON do pedido com o schema do Joga 5")
    checar(pedido["itens"][0]["equipes"][0]["nome"] == "Heisenberg FC" and len(pedido["itens"][0]["equipes"][0]["atletas"]) == 2, "JSON com o time e os 2 atletas")
    checar(pedido["entrega"]["situacao"] == "A DEFINIR", "entrega a definir no JSON")
    pg.context.close()

    # ---------- Cartões de compartilhamento ----------
    import re as _re
    raiz = Path(__file__).resolve().parent.parent
    idx = (raiz / "index.html").read_text(encoding="utf-8")
    checar(all(f'property="og:{k}"' in idx for k in ("title", "description", "image", "url")) and 'twitter:card" content="summary_large_image"' in idx, "início: og:title/description/image/url e twitter:card")
    checar(_re.search(r'og:image" content="https://[^"]+\.jpg"', idx) is not None, "início: og:image com endereço completo")
    paginas = sorted((raiz / "pages/times").glob("*.html"))
    checar(len(paginas) == 14, f"14 páginas de compartilhamento ({len(paginas)})")
    ok = True
    for pg_c in paginas:
        t = pg_c.read_text(encoding="utf-8"); slug = pg_c.stem
        img = raiz / f"assets/img/compartilhar/times/{slug}.jpg"
        ok &= img.exists() and f"compartilhar/times/{slug}.jpg" in t and f"url=../time.html#{slug}" in t and f"pages/times/{slug}.html" in t
    checar(ok, "cada time: cartão 1200×630 próprio, og:url próprio e redirecionamento para a sua grade")
    from PIL import Image as _Im
    checar(all(_Im.open(x).size == (1200, 630) and x.stat().st_size < 300_000 for x in (raiz / "assets/img/compartilhar/times").glob("*.jpg")), "cartões 1200×630 e abaixo de 300 KB (WhatsApp)")
    pg = nova(1440)
    pg.goto(BASE + "pages/times/miyagi-antlers.html"); pg.wait_for_timeout(800)
    checar(pg.url.endswith("pages/time.html#miyagi-antlers") and "Miyagi Antlers" in pg.inner_text("h1"), "página de compartilhamento abre a grade do time")
    pg.context.grant_permissions(["clipboard-read", "clipboard-write"])
    pg.evaluate("navigator.share = undefined")
    pg.click("[data-compartilhar]"); pg.wait_for_timeout(300)
    copiado = pg.evaluate("navigator.clipboard.readText()")
    checar(copiado.endswith("pages/times/miyagi-antlers.html") and "Link copiado" in pg.inner_text("[data-compartilhar-aviso]"), "'Compartilhar com o time' copia o link do cartão do time")
    pg.context.close()

    # ---------- Time inexistente ----------
    pg = nova(390)
    pg.goto(BASE + "pages/time.html#nao-existe"); pg.wait_for_timeout(300)
    checar(pg.is_visible("[data-nao-encontrado]") and not pg.is_visible("[data-time-topo]"), "time inexistente: aviso e link para os times")
    pg.context.close()

    checar(not erros, "sem erro no console" + ("" if not erros else ": " + " | ".join(erros[:5])))
    nav.close()

print(f"\n{total - len(falhas)}/{total} verificações OK")
sys.exit(1 if falhas else 0)
