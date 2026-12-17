#!/usr/bin/env python3
"""Gera os cartões de compartilhamento (1200 × 630, JPEG) de cada time do Cine Joga 5.

Uso:  python3 tools/gerar_cartoes.py
Saída: assets/img/compartilhar/times/<slug>.jpg

Composição: quadra do Joga 5 ao fundo, película de filme em cima e embaixo (a mesma divisa do site),
logo do torneio, "Monte sua grade do time" + nome do time à esquerda e o escudo à direita.
Os times e a ordem vêm de assets/js/dados/times.js. Fontes: Poppins (OFL), instalada no sistema.
"""
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
IMG = RAIZ / "assets" / "img"
SAIDA = IMG / "compartilhar" / "times"
FONTES_SISTEMA = Path("/usr/share/fonts/truetype/google-fonts")
L, A = 1200, 630
NOITE, OURO, CREME = (3, 24, 45), (217, 164, 65), (252, 228, 182)


def times():
    js = (RAIZ / "assets/js/dados/times.js").read_text(encoding="utf-8")
    return re.findall(r'time\("([^"]+)", "([^"]+)", \'(J5-\d+)\'\)', js)


def fonte(nome, tam):
    return ImageFont.truetype(str(FONTES_SISTEMA / nome), tam)


def pelicula(d, y, h=40):
    """Película: base escura, borda dourada, furos claros e quadros dourados (período 88 px, como no CSS)."""
    d.rectangle([0, y, L, y + h], fill=(29, 20, 10))
    d.rectangle([0, y, L, y + 1], fill=OURO)
    d.rectangle([0, y + h - 2, L, y + h], fill=OURO)
    for x in range(0, L, 22):
        d.rectangle([x + 7, y + 6, x + 14, y + 10], fill=(241, 212, 142))
        d.rectangle([x + 7, y + h - 11, x + 14, y + h - 7], fill=(241, 212, 142))
    for x in range(0, L, 88):
        d.rectangle([x + 4, y + 14, x + 83, y + h - 15], fill=(140, 104, 40))


def quebrar(texto, f, largura, d):
    """Uma linha se couber; senão, a divisão em duas linhas mais equilibrada."""
    if d.textlength(texto, font=f) <= largura:
        return [texto]
    p = texto.split()
    if len(p) == 1:
        return [texto]
    opcoes = [[" ".join(p[:i]), " ".join(p[i:])] for i in range(1, len(p))]
    return min(opcoes, key=lambda ls: max(d.textlength(l, font=f) for l in ls))


def fundo():
    q = Image.open(IMG / "joga5/joga5_quadra.webp").convert("RGB")
    esc = max(L / q.width, A / q.height)
    q = q.resize((round(q.width * esc), round(q.height * esc)), Image.LANCZOS)
    q = q.crop(((q.width - L) // 2, (q.height - A) // 2, (q.width - L) // 2 + L, (q.height - A) // 2 + A))
    veu = Image.new("RGB", (L, A), NOITE)
    mascara = Image.linear_gradient("L").rotate(90).resize((L, A))   # 255 à esquerda → 0 à direita
    mascara = mascara.point(lambda v: int(120 + v * 0.5))
    return Image.composite(veu, q, mascara)


def cartao(slug, nome, ref, logo, f_rotulo, f_pe):
    img = fundo()
    d = ImageDraw.Draw(img)
    pelicula(d, 0); pelicula(d, A - 40)

    # escudo à direita, com brilho dourado atrás
    esc = Image.open(IMG / f"escudos/{slug}.webp").convert("RGBA")
    esc.thumbnail((380, 430), Image.LANCZOS)
    cx, cy = 950, A // 2
    brilho = Image.new("RGBA", (L, A), (0, 0, 0, 0))
    ImageDraw.Draw(brilho).ellipse([cx - 250, cy - 250, cx + 250, cy + 250], fill=OURO + (90,))
    img.paste(brilho.filter(ImageFilter.GaussianBlur(70)), (0, 0), brilho.filter(ImageFilter.GaussianBlur(70)))
    sombra = Image.new("RGBA", esc.size, (0, 0, 0, 0)); sombra.putalpha(esc.getchannel("A").point(lambda v: v * 0.55))
    sombra = sombra.filter(ImageFilter.GaussianBlur(14))
    img.paste(sombra, (cx - esc.width // 2 + 8, cy - esc.height // 2 + 16), sombra)
    img.paste(esc, (cx - esc.width // 2, cy - esc.height // 2), esc)

    # texto à esquerda
    x = 64
    img.paste(logo, (x, 76), logo)
    d.text((x + 128, 98), "CINE JOGA 5", font=f_rotulo, fill=CREME)
    d.text((x + 128, 134), "TORNEIO 2027  ×  ARDOS", font=f_pe, fill=OURO)
    d.text((x, 248), "MONTE SUA GRADE DO TIME", font=f_rotulo, fill=OURO)
    tam = 78
    while True:
        f_nome = fonte("Poppins-Bold.ttf", tam)
        linhas = quebrar(nome, f_nome, 600, d)
        if all(d.textlength(l, font=f_nome) <= 600 for l in linhas) or tam <= 44:
            break
        tam -= 4
    y = 290
    for linha in linhas:
        d.text((x, y), linha, font=f_nome, fill=(255, 255, 255))
        y += int(tam * 1.12)
    y = min(y + 14, A - 118)
    d.text((x, y), "Jogo de camisa oficial do torneio", font=f_pe, fill=(230, 220, 203))
    d.text((x, y + 30), "Tamanho, nome e número de cada atleta", font=f_pe, fill=(230, 220, 203))
    SAIDA.mkdir(parents=True, exist_ok=True)
    img.save(SAIDA / f"{slug}.jpg", "JPEG", quality=84, optimize=False, progressive=True)


def main():
    logo = Image.open(IMG / "joga5/joga5_logo_palco.webp").convert("RGBA")
    logo.thumbnail((108, 108), Image.LANCZOS)
    m = Image.new("L", logo.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *logo.size], 18, fill=255)
    logo.putalpha(m)
    f_rotulo, f_pe = fonte("Poppins-Bold.ttf", 30), fonte("Poppins-Medium.ttf", 22)
    lista = times()
    for slug, nome, ref in lista:
        cartao(slug, nome, ref, logo, f_rotulo, f_pe)
    print(f"{len(lista)} cartões em {SAIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
