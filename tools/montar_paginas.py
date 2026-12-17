"""Monta as páginas da loja a partir de tools/fontes/ e tools/parciais/.

Uso (na raiz do projeto):  python3 tools/montar_paginas.py

O que faz: troca {{CABECA}}, {{TOPO}} e {{RODAPE}} pelos parciais, ajusta o caminho
até a raiz ({{R}}) e marca o item atual do menu. Grava index.html e pages/*.html.
O que não faz: não minifica, não baixa nada, não altera imagens.
Para mudar cabeçalho ou rodapé, edite o parcial e rode de novo.
"""
import html
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PARCIAIS = RAIZ / "tools" / "parciais"
FONTES = RAIZ / "tools" / "fontes"

# Endereço público (GitHub Pages). Os metadados de compartilhamento usam endereço completo,
# porque WhatsApp e redes sociais não aceitam caminho relativo na imagem (og:image).
URL_BASE = "https://victormordekai.github.io/loja_ardos_joga5/"   # PENDENTE: domínio da loja; o repositório é privado

# página -> (destino, caminho até a raiz, item atual do menu)
PAGINAS = {
    "index.html": ("index.html", "", "TIMES"),
    "time.html": ("pages/time.html", "../", "TIMES"),
    "carrinho.html": ("pages/carrinho.html", "../", "CARRINHO"),
    "privacidade.html": ("pages/privacidade.html", "../", None),
    "tabela_de_medidas.html": ("pages/tabela_de_medidas.html", "../", None),
}
MARCAS_MENU = ("TIMES", "CARRINHO")


def ler(caminho: Path) -> str:
    return caminho.read_text(encoding="utf-8")


def montar(nome: str) -> None:
    destino, raiz, atual = PAGINAS[nome]
    texto = ler(FONTES / nome)
    titulo = re.search(r"<title>(.*?)</title>", texto).group(1)
    descricao = re.search(r'<meta name="description" content="(.*?)">', texto).group(1)
    url_pagina = URL_BASE + ("" if destino == "index.html" else destino)
    for marcador, parcial in (("{{CABECA}}", "cabeca.html"), ("{{TOPO}}", "topo.html"), ("{{RODAPE}}", "rodape.html")):
        texto = texto.replace(marcador, ler(PARCIAIS / parcial).rstrip("\n"))
    for marca in MARCAS_MENU:
        texto = texto.replace("{{ATUAL_" + marca + "}}", ' aria-current="page"' if marca == atual and nome != "index.html" else "")
    texto = texto.replace("{{R}}", raiz)
    texto = (texto.replace("{{TITULO}}", html.escape(html.unescape(titulo), quote=True))
                  .replace("{{DESCRICAO}}", html.escape(html.unescape(descricao), quote=True))
                  .replace("{{URL_PAGINA}}", url_pagina)
                  .replace("{{URL_BASE}}", URL_BASE))
    if "{{" in texto:
        raise SystemExit(f"{nome}: marcador sem substituição")
    saida = RAIZ / destino
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(texto, encoding="utf-8")
    print("montada:", destino)


# ---------- Páginas de compartilhamento por time ----------
# O endereço da grade (pages/time.html#<slug>) leva o time depois do "#", que WhatsApp, Facebook,
# Instagram, LinkedIn e X não leem: todos mostrariam o mesmo cartão. Por isso cada time tem uma
# página curta em pages/times/<slug>.html, só com o cartão do time (tools/gerar_cartoes.py)
# e um redirecionamento imediato para a grade.
MODELO_COMPARTILHAR = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#03182d">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Cine Joga 5 · Torneio 2027 × ARDOS">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{imagem}">
<meta property="og:image:secure_url" content="{imagem}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{titulo}">
<meta name="twitter:description" content="{descricao}">
<meta name="twitter:image" content="{imagem}">
<meta name="twitter:image:alt" content="{alt}">
<link rel="icon" type="image/png" sizes="32x32" href="../../assets/img/marcas/favicon_32.png">
<meta http-equiv="refresh" content="0; url=../time.html#{slug}">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#03182d;color:#fce4b6;font:600 1.1rem system-ui,sans-serif;text-align:center}}a{{color:#fff}}</style>
</head>
<body>
<p>Abrindo a grade do time {nome_html}…<br><a href="../time.html#{slug}">Clique aqui se não abrir sozinho</a></p>
</body>
</html>
"""


def times():
    js = ler(RAIZ / "assets/js/dados/times.js")
    return re.findall(r'time\("([^"]+)", "([^"]+)", \'(J5-\d+)\'\)', js)


def montar_compartilhamento() -> None:
    pasta = RAIZ / "pages" / "times"
    pasta.mkdir(parents=True, exist_ok=True)
    lista = times()
    for slug, nome, _ref in lista:
        if not (RAIZ / f"assets/img/compartilhar/times/{slug}.jpg").exists():
            raise SystemExit(f"falta o cartão de {slug}: rode python3 tools/gerar_cartoes.py")
        e = lambda t: html.escape(t, quote=True)
        texto = MODELO_COMPARTILHAR.format(
            titulo=e(f"Monte sua grade do time {nome} · Cine Joga 5"),
            descricao=e(f"Jogo de camisa oficial do {nome} no Cine Joga 5 · Torneio 2027. Informe tamanho, nome e número de cada atleta. Produção ARDOS."),
            url=URL_BASE + f"pages/times/{slug}.html",
            imagem=URL_BASE + f"assets/img/compartilhar/times/{slug}.jpg",
            alt=e(f"Escudo do {nome} e o texto: Monte sua grade do time {nome}, Cine Joga 5 · Torneio 2027."),
            slug=slug, nome_html=e(nome))
        (pasta / f"{slug}.html").write_text(texto, encoding="utf-8")
    print(f"montadas: {len(lista)} páginas de compartilhamento em pages/times/")


if __name__ == "__main__":
    for pagina in PAGINAS:
        montar(pagina)
    montar_compartilhamento()
