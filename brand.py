"""Identidade visual @coach_neto — extraída da arte de marca."""

C = {
    "black":   "#070707",
    "panel":   "#111111",
    "line":    "#262626",
    "white":   "#FFFFFF",
    "muted":   "#9B9B9B",
    "dim":     "#6E6E6E",
    "orange":  "#FF6D00",
    "orange2": "#FF9440",
    "ember":   "#7A3300",
}

W, H = 1080, 1350


def sawtooth(x0, y0, x1, y1, n=6, drop=0.30):
    """Picos agudos a cada série, sobre uma linha de base que DESCE ao longo das semanas.
    Em SVG o y cresce para baixo, então descer a pressão significa aumentar o y."""
    span = (x1 - x0) / n
    rng = y1 - y0
    base_ini = y0 + rng * 0.34          # pressão de repouso no começo
    base_fim = base_ini + rng * drop    # mais baixa (y maior) no fim
    pts = []
    for i in range(n + 1):
        t = i / n
        base = base_ini + (base_fim - base_ini) * t
        x = x0 + span * i
        pts.append((x, base))
        if i < n:
            pts.append((x + span * 0.32, base - rng * 0.30))
            pts.append((x + span * 0.62, base))
    return pts, (x0, base_ini, x1, base_fim)


def path(pts):
    return " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(pts))


def svg_pressao(w=820, h=380):
    pts, (bx0, by0, bx1, by1) = sawtooth(70, 60, w - 30, h - 70)
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <defs><linearGradient id="g1" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{C['orange']}" stop-opacity=".38"/>
    <stop offset="1" stop-color="{C['orange']}" stop-opacity="0"/>
  </linearGradient></defs>
  <line x1="70" y1="{h-70}" x2="{w-30}" y2="{h-70}" stroke="{C['line']}" stroke-width="2"/>
  <path d="{path(pts)} L{w-30},{h-70} L70,{h-70} Z" fill="url(#g1)"/>
  <path d="{path(pts)}" fill="none" stroke="{C['orange']}" stroke-width="5"
        stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="{bx0}" y1="{by0}" x2="{bx1}" y2="{by1}" stroke="{C['white']}"
        stroke-width="3" stroke-dasharray="12 10" opacity=".9"/>
  <text x="{w-34}" y="{by1+36}" fill="{C['white']}" font-family="Mono" font-size="23"
        text-anchor="end" letter-spacing="2">PRESSÃO DE REPOUSO</text>
  <text x="70" y="44" fill="{C['orange']}" font-family="Mono" font-size="23"
        letter-spacing="2">PICOS DURANTE AS SÉRIES</text>
  <text x="70" y="{h-28}" fill="{C['dim']}" font-family="Mono" font-size="22"
        letter-spacing="2">SEMANAS DE TREINO &#8594;</text>
</svg>'''


def svg_forest(w=820, h=300):
    """Escala do tamanho de efeito com intervalo de confiança."""
    x0, x1 = 90, w - 60
    lo, hi = -1.2, 0.1                      # domínio do eixo
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    y = 132
    ticks = [-1.2, -0.9, -0.6, -0.3, 0.0]
    tk = "".join(
        f'<line x1="{sx(t):.1f}" y1="{y+46}" x2="{sx(t):.1f}" y2="{y+60}" stroke="{C["line"]}" stroke-width="2"/>'
        f'<text x="{sx(t):.1f}" y="{y+96}" fill="{C["dim"]}" font-family="Mono" font-size="22" '
        f'text-anchor="middle">{("%.1f" % t).replace("-","−").replace(".",",")}</text>'
        for t in ticks)
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <line x1="{x0}" y1="{y+46}" x2="{x1}" y2="{y+46}" stroke="{C['line']}" stroke-width="2"/>
  {tk}
  <line x1="{sx(0):.1f}" y1="34" x2="{sx(0):.1f}" y2="{y+46}" stroke="{C['dim']}"
        stroke-width="2" stroke-dasharray="8 8"/>
  <text x="{sx(0)-16:.1f}" y="30" fill="{C['dim']}" font-family="Mono" font-size="21"
        text-anchor="end">SEM EFEITO</text>
  <line x1="{sx(-1.06):.1f}" y1="{y}" x2="{sx(-0.48):.1f}" y2="{y}"
        stroke="{C['orange']}" stroke-width="8" stroke-linecap="round" opacity=".45"/>
  <line x1="{sx(-1.06):.1f}" y1="{y-26}" x2="{sx(-1.06):.1f}" y2="{y+26}" stroke="{C['orange']}" stroke-width="5"/>
  <line x1="{sx(-0.48):.1f}" y1="{y-26}" x2="{sx(-0.48):.1f}" y2="{y+26}" stroke="{C['orange']}" stroke-width="5"/>
  <circle cx="{sx(-0.77):.1f}" cy="{y}" r="19" fill="{C['orange']}"/>
  <text x="{sx(-0.77):.1f}" y="{y-44}" fill="{C['white']}" font-family="Archivo" font-weight="800"
        font-size="40" text-anchor="middle">&#8722;0,77</text>
  <text x="{x0}" y="{h-14}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="1">TAMANHO DE EFEITO (SMD) E INTERVALO DE CONFIANÇA 95%</text>
</svg>'''


def svg_escala(w=820, h=250):
    x0, x1 = 70, w - 60
    stop = x0 + (x1 - x0) * 0.62
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <defs><linearGradient id="g2" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{C['ember']}"/><stop offset="1" stop-color="{C['orange']}"/>
  </linearGradient></defs>
  <rect x="{x0}" y="104" width="{x1-x0}" height="26" rx="13" fill="{C['line']}"/>
  <rect x="{x0}" y="104" width="{stop-x0}" height="26" rx="13" fill="url(#g2)"/>
  <circle cx="{stop}" cy="117" r="24" fill="{C['white']}"/>
  <text x="{stop}" y="76" fill="{C['white']}" font-family="Archivo" font-weight="800"
        font-size="30" text-anchor="middle">PARE AQUI</text>
  <text x="{x0}" y="186" fill="{C['dim']}" font-family="Mono" font-size="23">LEVE</text>
  <text x="{stop}" y="186" fill="{C['orange']}" font-family="Mono" font-size="23"
        text-anchor="middle">FADIGA MODERADA</text>
  <text x="{x1}" y="186" fill="{C['dim']}" font-family="Mono" font-size="23"
        text-anchor="end">FALHA</text>
  <line x1="{x1-46}" y1="96" x2="{x1-10}" y2="138" stroke="{C['dim']}" stroke-width="5"/>
  <line x1="{x1-10}" y1="96" x2="{x1-46}" y2="138" stroke="{C['dim']}" stroke-width="5"/>
</svg>'''


def svg_protocolo(w=820, h=290):
    """Linha do tempo de uma sessao de handgrip isometrico: 4 x 2 min, 30% CVM."""
    x0, x1 = 70, w - 40
    n, larg_c, larg_d = 4, 0.14, 0.115   # proporcoes de contracao e descanso
    total = n * larg_c + (n - 1) * larg_d
    esc = (x1 - x0) / total
    y, alt = 110, 56
    partes, x = [], x0
    for i in range(n):
        partes.append(f'<rect x="{x:.1f}" y="{y}" width="{larg_c*esc:.1f}" height="{alt}" '
                      f'fill="{C["orange"]}"/>')
        partes.append(f'<text x="{x + larg_c*esc/2:.1f}" y="{y+37}" fill="{C["black"]}" '
                      f'font-family="Archivo" font-weight="800" font-size="26" '
                      f'text-anchor="middle">2 min</text>')
        x += larg_c * esc
        if i < n - 1:
            partes.append(f'<rect x="{x:.1f}" y="{y+18}" width="{larg_d*esc:.1f}" height="{alt-36}" '
                          f'fill="{C["line"]}"/>')
            x += larg_d * esc
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="{x0}" y="70" fill="{C['orange']}" font-family="Mono" font-size="23"
        letter-spacing="2">UMA SESSÃO</text>
  {"".join(partes)}
  <text x="{x0}" y="{y+108}" fill="{C['dim']}" font-family="Mono" font-size="22"
        letter-spacing="1">30% DA FORÇA MÁXIMA</text>
  <text x="{x1}" y="{y+108}" fill="{C['dim']}" font-family="Mono" font-size="22"
        letter-spacing="1" text-anchor="end">4 MIN DE INTERVALO</text>
  <line x1="{x0}" y1="{y+130}" x2="{x1}" y2="{y+130}" stroke="{C['line']}" stroke-width="1"/>
  <text x="{x0}" y="{y+168}" fill="{C['white']}" font-family="Archivo" font-weight="800"
        font-size="30">3 SESSÕES POR SEMANA</text>
</svg>'''


def svg_mmhg(w=820, h=330):
    """Queda da pressao de repouso em mmHg, com intervalo de confianca."""
    x0, x1 = 78, w - 150
    lim = 12.0                                    # escala do eixo, em mmHg
    px = lambda v: x0 + (v / lim) * (x1 - x0)
    barras = [("SISTÓLICA", 8.2, 10.9, 5.5, 108), ("DIASTÓLICA", 4.1, 6.3, 1.9, 208)]
    out = []
    for rot, val, lo, hi, y in barras:
        out.append(f'<text x="{x0}" y="{y-26}" fill="{C["dim"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2">{rot}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{px(val)-x0:.1f}" height="44" '
                   f'fill="{C["orange"]}"/>')
        out.append(f'<line x1="{px(hi):.1f}" y1="{y+22}" x2="{px(lo):.1f}" y2="{y+22}" '
                   f'stroke="{C["black"]}" stroke-width="3" opacity=".55"/>')
        for b in (lo, hi):
            out.append(f'<line x1="{px(b):.1f}" y1="{y+8}" x2="{px(b):.1f}" y2="{y+36}" '
                       f'stroke="{C["black"]}" stroke-width="3" opacity=".55"/>')
        out.append(f'<text x="{px(val)+22:.1f}" y="{y+37}" fill="{C["white"]}" '
                   f'font-family="Archivo" font-weight="800" font-size="40">'
                   f'&#8722;{("%.1f" % val).replace(".", ",")}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <text x="{x0}" y="{h-26}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="1">QUEDA DA PRESSÃO DE REPOUSO, EM mmHg · BARRA ESCURA = IC 95%</text>
</svg>'''


def svg_manometro(w=440, h=620):
    """Manometro com ponteiro na faixa alta, e o traco do pulso abaixo."""
    import math
    t, cx, cy, r = C["orange"], 220, 300, 150

    def pt(ang, raio):
        a = math.radians(180 - ang)
        return cx + raio * math.cos(a), cy - raio * math.sin(a)

    arco_base = f'M{pt(0, r)[0]:.1f},{pt(0, r)[1]:.1f} A{r},{r} 0 0 1 {pt(180, r)[0]:.1f},{pt(180, r)[1]:.1f}'
    x1, y1 = pt(118, r); x2, y2 = pt(180, r)
    arco_alto = f'M{x1:.1f},{y1:.1f} A{r},{r} 0 0 1 {x2:.1f},{y2:.1f}'
    ticks = ""
    for a in range(0, 181, 20):
        xa, ya = pt(a, r - 26); xb, yb = pt(a, r - 6)
        ticks += (f'<line x1="{xa:.1f}" y1="{ya:.1f}" x2="{xb:.1f}" y2="{yb:.1f}" '
                  f'stroke="{C["white"]}" stroke-width="4" opacity=".45"/>')
    px, py = pt(142, r - 40)
    pulso = ("M60,470 L118,470 L140,432 L162,516 L186,452 L208,470 L268,470 "
             "L290,440 L312,500 L334,470 L392,470")
    return f'''<svg viewBox="0 0 {w} {h}" width="100%" fill="none"
     stroke-linecap="round" stroke-linejoin="round">
  <path d="{arco_base}" stroke="{C['white']}" stroke-width="8" opacity=".30"/>
  <path d="{arco_alto}" stroke="{t}" stroke-width="12"/>
  {ticks}
  <line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" stroke="{C['white']}" stroke-width="9"/>
  <circle cx="{cx}" cy="{cy}" r="17" fill="{t}"/>
  <path d="{pulso}" stroke="{t}" stroke-width="7"/>
</svg>'''


def svg_halter(w=440, h=620):
    """Halter e disco — ilustracao de apoio para slides de exercicio."""
    t = C["orange"]
    return f'''<svg viewBox="0 0 {w} {h}" width="100%" fill="none"
     stroke-linecap="round" stroke-linejoin="round">
  <line x1="96" y1="310" x2="344" y2="310" stroke="{C['white']}" stroke-width="10"/>
  <rect x="120" y="248" width="30" height="124" rx="10" stroke="{t}" stroke-width="7"/>
  <rect x="78" y="272" width="26" height="76" rx="9" stroke="{t}" stroke-width="7"/>
  <rect x="290" y="248" width="30" height="124" rx="10" stroke="{t}" stroke-width="7"/>
  <rect x="336" y="272" width="26" height="76" rx="9" stroke="{t}" stroke-width="7"/>
  <path d="M150 200 C190 164 250 164 290 200" stroke="{C['white']}" stroke-width="4" opacity=".4"/>
  <path d="M150 420 C190 456 250 456 290 420" stroke="{C['white']}" stroke-width="4" opacity=".4"/>
</svg>'''


def svg_pulmao(w=440, h=620):
    """Pulmoes e via aerea — ilustracao para o slide de respiracao."""
    t = C["orange"]
    return f'''<svg viewBox="0 0 {w} {h}" width="100%" fill="none"
     stroke-linecap="round" stroke-linejoin="round">
  <line x1="220" y1="150" x2="220" y2="268" stroke="{t}" stroke-width="8"/>
  <path d="M220 268 C220 268 176 282 160 300" stroke="{t}" stroke-width="7"/>
  <path d="M220 268 C220 268 264 282 280 300" stroke="{t}" stroke-width="7"/>
  <path d="M158 302 C112 330 96 404 116 452 C132 490 176 496 194 466
           C208 442 210 360 200 306 Z" stroke="{C['white']}" stroke-width="7"/>
  <path d="M282 302 C328 330 344 404 324 452 C308 490 264 496 246 466
           C232 442 230 360 240 306 Z" stroke="{C['white']}" stroke-width="7"/>
  <path d="M170 340 C176 384 178 424 172 452" stroke="{C['white']}" stroke-width="4" opacity=".45"/>
  <path d="M270 340 C264 384 262 424 268 452" stroke="{C['white']}" stroke-width="4" opacity=".45"/>
  <circle cx="220" cy="140" r="12" fill="{t}"/>
</svg>'''


GRAPHICS = {"pressao": svg_pressao, "forest": svg_forest, "escala": svg_escala,
            "protocolo": svg_protocolo, "mmhg": svg_mmhg}

ILUSTRA = {"manometro": svg_manometro, "halter": svg_halter, "pulmao": svg_pulmao}


def svg_forca_massa(w=820, h=350):
    """Duas curvas dos 50 aos 80 anos: a massa cai devagar, a forca despenca."""
    x0, x1 = 96, w - 150
    y0, y1 = 44, h - 86
    def pt(ano, pct):
        x = x0 + (ano - 50) / 30 * (x1 - x0)
        y = y0 + (100 - pct) / 72 * (y1 - y0)
        return x, y
    massa = [pt(a, 100 * (0.993 ** (a - 50))) for a in range(50, 81)]
    forca = [pt(a, 100 * (0.970 ** (a - 50))) for a in range(50, 81)]
    fm_x, fm_y = massa[-1]
    ff_x, ff_y = forca[-1]
    ticks = ""
    for a in (50, 60, 70, 80):
        tx = pt(a, 100)[0]
        ticks += (f'<line x1="{tx:.1f}" y1="{y1}" x2="{tx:.1f}" y2="{y1+12}" '
                  f'stroke="{C["line"]}" stroke-width="2"/>'
                  f'<text x="{tx:.1f}" y="{y1+46}" fill="{C["dim"]}" font-family="Mono" '
                  f'font-size="23" text-anchor="middle">{a}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{C['line']}" stroke-width="2"/>
  {ticks}
  <path d="{path(massa)}" fill="none" stroke="{C['white']}" stroke-width="4"
        stroke-dasharray="11 9" opacity=".85" stroke-linecap="round"/>
  <path d="{path(forca)}" fill="none" stroke="{C['orange']}" stroke-width="6"
        stroke-linecap="round"/>
  <text x="{fm_x+18:.1f}" y="{fm_y+2:.1f}" fill="{C['white']}" font-family="Mono"
        font-size="23" letter-spacing="1">MASSA</text>
  <text x="{fm_x+18:.1f}" y="{fm_y+32:.1f}" fill="{C['muted']}" font-family="Archivo"
        font-weight="800" font-size="34">&#8722;19%</text>
  <text x="{ff_x+18:.1f}" y="{ff_y+2:.1f}" fill="{C['orange']}" font-family="Mono"
        font-size="23" letter-spacing="1">FOR&#199;A</text>
  <text x="{ff_x+18:.1f}" y="{ff_y+36:.1f}" fill="{C['orange']}" font-family="Archivo"
        font-weight="800" font-size="40">&#8722;60%</text>
  <text x="{x0}" y="{h-16}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="1">IDADE, EM ANOS &#8594;</text>
</svg>'''


GRAPHICS["forcamassa"] = svg_forca_massa


def svg_composicao(w=820, h=340):
    """Do peso perdido nos ensaios das canetas, quanto era gordura e quanto era massa magra."""
    x0, x1 = 78, w - 56
    larg = x1 - x0
    barras = [("SEMAGLUTIDA \u00b7 STEP 1", 70, 30, 104),
              ("TIRZEPATIDA \u00b7 SURMOUNT-1", 75, 25, 222)]
    out = []
    for rot, gord, magra, y in barras:
        wg = larg * gord / 100.0
        out.append(f'<text x="{x0}" y="{y-24}" fill="{C["dim"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2">{rot}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{wg:.1f}" height="56" fill="{C["ember"]}"/>')
        out.append(f'<rect x="{x0+wg:.1f}" y="{y}" width="{larg-wg:.1f}" height="56" '
                   f'fill="{C["orange"]}"/>')
        out.append(f'<text x="{x0+20}" y="{y+37}" fill="{C["white"]}" font-family="Archivo" '
                   f'font-weight="800" font-size="30">{gord}% GORDURA</text>')
        out.append(f'<text x="{x0+wg+20:.1f}" y="{y+37}" fill="{C["black"]}" '
                   f'font-family="Archivo" font-weight="800" font-size="30">{magra}%</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <text x="{x0}" y="{h-26}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="1">A FAIXA CLARA É O QUE SE PERDEU DE MASSA MAGRA</text>
</svg>'''


GRAPHICS["composicao"] = svg_composicao


# --- Cor da semana -----------------------------------------------------------
# O laranja da marca nao muda nunca: e a assinatura COACHNETO e o chevron de
# fundo. O que muda por ciclo editorial e o acento: palavra em cor no titulo,
# graficos, etiquetas e o botao do CTA.
MARCA = "#FF6D00"

PALETAS = {
    "laranja": {"orange": "#FF6D00", "orange2": "#FF9440", "ember": "#7A3300"},
    "ambar":   {"orange": "#E9A13B", "orange2": "#F3C888", "ember": "#6B4413"},
    "verde":   {"orange": "#46A88C", "orange2": "#84CBB6", "ember": "#1B4A3D"},
    "azul":    {"orange": "#5090C6", "orange2": "#93BDE0", "ember": "#1E3E5A"},
    "amarelo": {"orange": "#F2C53C", "orange2": "#F8E09A", "ember": "#6B5111"},
    "vinho":   {"orange": "#C2566A", "orange2": "#DD8E9C", "ember": "#5A1E29"},
    "roxo":    {"orange": "#A983F2", "orange2": "#D3C1F8", "ember": "#3F2A6B"},
}


def aplicar_cor(nome):
    """Troca o acento do carrossel. Sem efeito sobre MARCA."""
    C.update(PALETAS.get(nome, PALETAS["laranja"]))
    return nome if nome in PALETAS else "laranja"

def svg_perdamagra(w=820, h=404):
    """Quanto de massa magra se perdeu em 6 meses, com o mesmo peso perdido (LITOE, 2017)."""
    x0 = 78
    larg = (w - 150) - x0
    topo = 2.7
    linhas = [("SÓ AERÓBIO", 2.7, 58, False),
              ("SÓ MUSCULAÇÃO", 1.0, 174, True),
              ("OS DOIS JUNTOS", 1.7, 290, False)]
    out = []
    for rot, kg, y, destaque in linhas:
        wb = larg * kg / topo
        cor = C["orange"] if destaque else C["ember"]
        out.append(f'<text x="{x0}" y="{y-22}" fill="{C["dim"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2">{rot}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{wb:.1f}" height="58" fill="{cor}"/>')
        txt = f'{kg:.1f}'.replace(".", ",") + " kg"
        cv = C["white"] if destaque else C["muted"]
        out.append(f'<text x="{x0+wb+18:.1f}" y="{y+41}" fill="{cv}" font-family="Archivo" '
                   f'font-weight="800" font-size="34">{txt}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <text x="{x0}" y="{h-16}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="1">TODOS OS GRUPOS PERDERAM O MESMO PESO: CERCA DE 9%</text>
</svg>'''


GRAPHICS["perdamagra"] = svg_perdamagra

def svg_destino(w=820, h=210):
    """Para onde vai a glicose de uma refeicao: cerca de 80% vai para o musculo."""
    x0 = 70
    larg = (w - 60) - x0
    wm = larg * 0.80
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <rect x="{x0}" y="26" width="{wm:.1f}" height="96" fill="{C['orange']}"/>
  <rect x="{x0+wm:.1f}" y="26" width="{larg-wm:.1f}" height="96" fill="{C['ember']}"/>
  <text x="{x0+34}" y="94" fill="{C['black']}" font-family="Archivo"
        font-weight="800" font-size="54">80% MÚSCULO</text>
  <text x="{x0}" y="166" fill="{C['orange']}" font-family="Mono" font-size="23"
        letter-spacing="1">O MAIOR DESTINO</text>
  <text x="{x0+larg}" y="166" fill="{C['dim']}" font-family="Mono" font-size="23"
        letter-spacing="1" text-anchor="end">O RESTO DO CORPO</text>
</svg>'''


GRAPHICS["destino"] = svg_destino



def svg_semana48(w=820, h=300):
    """Treinar seg/qua/sex cobre a semana quase inteira, porque cada sessao
    deixa a sensibilidade a insulina melhor por ate 48 h."""
    x0 = 70
    larg = (w - 60) - x0
    cel = larg / 7.0
    dias = ["SEG", "TER", "QUA", "QUI", "SEX", "SAB", "DOM"]
    treino = {0, 2, 4}
    coberto = {0, 1, 2, 3, 4, 5}
    out = []
    for i, d in enumerate(dias):
        x = x0 + i * cel
        cor = C["orange"] if i in coberto else C["line"]
        out.append(f'<rect x="{x+3:.1f}" y="118" width="{cel-6:.1f}" height="54" fill="{cor}"/>')
        rot = C["white"] if i in coberto else C["dim"]
        out.append(f'<text x="{x+cel/2:.1f}" y="206" fill="{rot}" font-family="Mono" '
                   f'font-size="24" letter-spacing="1" text-anchor="middle">{d}</text>')
        if i in treino:
            out.append(f'<circle cx="{x+cel/2:.1f}" cy="86" r="13" fill="{C["white"]}"/>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="{x0}" y="48" fill="{C['dim']}" font-family="Mono" font-size="23"
        letter-spacing="2">O PONTO BRANCO É UM TREINO</text>
  {"".join(out)}
  <text x="{x0}" y="268" fill="{C['white']}" font-family="Archivo" font-weight="800"
        font-size="30">Três sessões cobrem seis dos sete dias.</text>
</svg>'''


GRAPHICS["semana48"] = svg_semana48


def svg_semanadupla(w=820, h=452):
    """Os mesmos tres treinos na semana, arrumados de dois jeitos. Cada sessao
    deixa a sensibilidade a insulina melhor por ate 48 h: o dia do treino e o
    seguinte. Alternado cobre 6 dias; tudo seguido cobre 4."""
    dias = ["SEG", "TER", "QUA", "QUI", "SEX", "SAB", "DOM"]
    x0 = 56
    larg = 520
    cel = larg / 7.0
    out = []

    def linha(y_rot, y_dot, y_cel, y_dia, rotulo, treino, coberto, total):
        out.append(f'<text x="{x0}" y="{y_rot}" fill="{C["white"]}" font-family="Mono" '
                   f'font-size="24" letter-spacing="2">{rotulo}</text>')
        for i, d in enumerate(dias):
            x = x0 + i * cel
            cor = C["orange"] if i in coberto else C["line"]
            out.append(f'<rect x="{x+3:.1f}" y="{y_cel}" width="{cel-6:.1f}" height="52" '
                       f'fill="{cor}"/>')
            rot = C["white"] if i in coberto else C["dim"]
            out.append(f'<text x="{x+cel/2:.1f}" y="{y_dia}" fill="{rot}" font-family="Mono" '
                       f'font-size="20" letter-spacing="1" text-anchor="middle">{d}</text>')
            if i in treino:
                out.append(f'<circle cx="{x+cel/2:.1f}" cy="{y_dot}" r="12" '
                           f'fill="{C["white"]}"/>')
        out.append(f'<text x="{w-24}" y="{y_cel+30}" fill="{C["white"]}" font-family="Archivo" '
                   f'font-weight="800" font-size="52" text-anchor="end">{total}</text>')
        out.append(f'<text x="{w-24}" y="{y_cel+58}" fill="{C["dim"]}" font-family="Mono" '
                   f'font-size="20" letter-spacing="2" text-anchor="end">DIAS COBERTOS</text>')

    linha(66, 100, 118, 198, "TREINO SEG \u00b7 QUA \u00b7 SEX", {0, 2, 4}, {0, 1, 2, 3, 4, 5}, "6")
    linha(284, 318, 336, 416, "TREINO SEG \u00b7 TER \u00b7 QUA", {0, 1, 2}, {0, 1, 2, 3}, "4")

    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="{x0}" y="22" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">CADA TREINO PROTEGE O DIA DELE E O SEGUINTE</text>
  {"".join(out)}
  <line x1="{x0}" y1="234" x2="{w-24}" y2="234" stroke="{C['line']}" stroke-width="2"/>
</svg>'''


GRAPHICS["semanadupla"] = svg_semanadupla


def svg_janela(w=820, h=430):
    """SWAN: nas tres fases da transicao, o ganho de gordura dobra de ritmo e a
    massa magra passa a cair. Antes e depois, as duas curvas ficam paradas."""
    fases = [("ANTES", "8 a 2 anos antes", 1.0, 0.2),
             ("TRANSI\u00c7\u00c3O", "2 antes a 1,5 depois", 1.7, -0.2),
             ("DEPOIS", "pos-menopausa", 0.0, 0.0)]
    x0, larg = 70, w - 150
    passo = larg / 3.0
    zero, esc = 250, 95.0          # y do zero e pixels por % ao ano
    out = [f'<line x1="{x0-10}" y1="{zero}" x2="{w-60}" y2="{zero}" '
           f'stroke="{C["line"]}" stroke-width="2"/>']
    for i, (nome, periodo, gord, magra) in enumerate(fases):
        cx = x0 + passo * i + passo / 2
        for k, (val, cor, lado) in enumerate(((gord, C["orange"], -1), (magra, C["white"], 1))):
            bw = 54
            bx = cx + lado * 6 + (bw + 2) * (0 if lado < 0 else 1) - bw
            alt = abs(val) * esc
            by = zero - alt if val >= 0 else zero
            if alt < 2:
                out.append(f'<rect x="{bx:.0f}" y="{zero-3}" width="{bw}" height="3" '
                           f'fill="{C["line"]}"/>')
            else:
                out.append(f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw}" height="{alt:.0f}" '
                           f'fill="{cor}"/>')
            if alt >= 2:
                rot = "+" if val > 0 else "\u2212"
                num = f"{abs(val):.1f}".replace(".", ",")
                ty = by - 12 if val >= 0 else by + alt + 26
                out.append(f'<text x="{bx+bw/2:.0f}" y="{ty:.0f}" fill="{cor}" '
                           f'font-family="Archivo" font-weight="800" font-size="26" '
                           f'text-anchor="middle">{rot}{num}%</text>')
        if abs(gord) < 0.05 and abs(magra) < 0.05:
            out.append(f'<text x="{cx:.0f}" y="{zero-18}" fill="{C["muted"]}" '
                       f'font-family="Archivo" font-weight="800" font-size="24" '
                       f'text-anchor="middle">sem mudan\u00e7a</text>')
        out.append(f'<text x="{cx:.0f}" y="{zero+78}" fill="{C["white"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2" text-anchor="middle">{nome}</text>')
        out.append(f'<text x="{cx:.0f}" y="{zero+104}" fill="{C["dim"]}" font-family="Mono" '
                   f'font-size="17" text-anchor="middle">{periodo}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="{x0}" y="30" fill="{C['dim']}" font-family="Mono" font-size="20"
        letter-spacing="2">MUDAN\u00c7A POR ANO</text>
  <rect x="{w-200}" y="54" width="22" height="22" fill="{C['orange']}"/>
  <text x="{w-170}" y="72" fill="{C['orange']}" font-family="Mono" font-size="20">GORDURA</text>
  <rect x="{w-200}" y="88" width="22" height="22" fill="{C['white']}"/>
  <text x="{w-170}" y="106" fill="{C['white']}" font-family="Mono" font-size="20">MASSA MAGRA</text>
  {"".join(out)}
</svg>'''


GRAPHICS["janela"] = svg_janela


def svg_osso(w=820, h=420):
    """LIFTMOR: mudanca na densidade ossea em 8 meses, carga pesada contra
    exercicio leve em casa."""
    locais = [("COLUNA LOMBAR", 2.9, -1.2), ("COLO DO F\u00caMUR", 0.3, -1.9)]
    x0, larg = 70, w - 150
    passo = larg / 2.0
    zero, esc = 215, 40.0
    out = [f'<line x1="{x0-10}" y1="{zero}" x2="{w-60}" y2="{zero}" '
           f'stroke="{C["line"]}" stroke-width="2"/>']
    for i, (nome, pesado, leve) in enumerate(locais):
        cx = x0 + passo * i + passo / 2
        for val, cor, lado in ((pesado, C["orange"], -1), (leve, C["muted"], 1)):
            bw = 60
            bx = cx + lado * 7 + (bw + 2) * (0 if lado < 0 else 1) - bw
            alt = abs(val) * esc
            by = zero - alt if val >= 0 else zero
            out.append(f'<rect x="{bx:.0f}" y="{by:.0f}" width="{bw}" height="{alt:.0f}" '
                       f'fill="{cor}"/>')
            rot = "+" if val > 0 else "\u2212"
            num = f"{abs(val):.1f}".replace(".", ",")
            ty = by - 12 if val >= 0 else by + alt + 28
            out.append(f'<text x="{bx+bw/2:.0f}" y="{ty:.0f}" fill="{cor}" '
                       f'font-family="Archivo" font-weight="800" font-size="30" '
                       f'text-anchor="middle">{rot}{num}%</text>')
        out.append(f'<text x="{cx:.0f}" y="{zero+150}" fill="{C["white"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2" text-anchor="middle">{nome}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="{x0}" y="30" fill="{C['dim']}" font-family="Mono" font-size="20"
        letter-spacing="2">DENSIDADE \u00d3SSEA EM 8 MESES</text>
  <rect x="{w-230}" y="52" width="22" height="22" fill="{C['orange']}"/>
  <text x="{w-200}" y="70" fill="{C['orange']}" font-family="Mono" font-size="20">CARGA PESADA</text>
  <rect x="{w-230}" y="86" width="22" height="22" fill="{C['muted']}"/>
  <text x="{w-200}" y="104" fill="{C['muted']}" font-family="Mono" font-size="20">LEVE, EM CASA</text>
  {"".join(out)}
</svg>'''


GRAPHICS["osso"] = svg_osso


def svg_carga(w=820, h=380):
    """Messier 2005: cada 1 kg perdido tira cerca de 4 kg de carga do joelho
    a cada passo."""
    x0 = 78
    larg = (w - 190) - x0
    linhas = [("PESO QUE SAI DO CORPO", 1, 76, False),
              ("CARGA QUE SAI DO JOELHO, A CADA PASSO", 4, 214, True)]
    out = []
    for rot, kg, y, destaque in linhas:
        wb = larg * kg / 4.0
        cor = C["orange"] if destaque else C["ember"]
        out.append(f'<text x="{x0}" y="{y-22}" fill="{C["dim"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2">{rot}</text>')
        out.append(f'<rect x="{x0}" y="{y}" width="{wb:.1f}" height="66" fill="{cor}"/>')
        txt = ("\u2248 " if destaque else "") + f"{kg} kg"
        cv = C["white"] if destaque else C["muted"]
        out.append(f'<text x="{x0+wb+20:.1f}" y="{y+47}" fill="{cv}" font-family="Archivo" '
                   f'font-weight="800" font-size="40">{txt}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <text x="{x0}" y="{h-20}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="1">MEDIDO NA CAMINHADA, EM ADULTOS COM ARTROSE DE JOELHO</text>
</svg>'''


GRAPHICS["carga"] = svg_carga


def svg_joelho(w=680, h=880):
    """Joelho de frente, como numa radiografia, com sinais de artrose:
    espaco articular reduzido de um lado e osteofitos nas bordas.
    Desenho original, usado como foto da capa (slot de 680x880)."""
    t = C["orange"]
    osso = "#DCD7E8"
    femur = ("M395 0 L398 220 C396 270 345 300 338 352 C334 386 344 412 368 420 "
             "C392 426 422 424 436 410 C443 401 459 401 466 410 C480 424 512 425 534 419 "
             "C556 412 568 392 564 360 C558 306 506 272 504 220 L506 0 Z")
    canal_f = ("M426 0 L428 226 C430 258 440 278 451 288 C462 278 472 258 474 226 L476 0 Z")
    tibia = ("M338 436 C356 428 408 427 434 430 C440 424 444 418 449 416 C453 422 455 428 457 430 "
             "C461 424 465 420 469 420 C472 428 474 436 478 442 C500 447 540 447 568 448 "
             "C574 474 560 504 528 524 C512 556 506 610 505 880 L408 880 C408 610 402 556 384 526 "
             "C350 504 332 472 338 436 Z")
    canal_t = "M432 610 C440 566 450 548 456 548 C462 548 472 566 480 610 L482 880 L430 880 Z"
    fibula = ("M552 506 C570 494 594 501 593 524 C591 547 581 554 579 573 L574 880 "
              "L558 880 L562 573 C555 554 543 526 552 506 Z")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{osso}" stop-opacity=".55"/>
      <stop offset=".5" stop-color="{osso}" stop-opacity=".22"/>
      <stop offset="1" stop-color="{osso}" stop-opacity=".55"/>
    </linearGradient>
    <radialGradient id="mole" cx="67%" cy="50%" r="46%">
      <stop offset="0" stop-color="#25222E" stop-opacity="1"/>
      <stop offset="1" stop-color="#070707" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#070707" stop-opacity="1"/>
      <stop offset=".2" stop-color="#070707" stop-opacity="0"/>
      <stop offset=".8" stop-color="#070707" stop-opacity="0"/>
      <stop offset="1" stop-color="#070707" stop-opacity="1"/>
    </linearGradient>
    <filter id="brilho" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect width="{w}" height="{h}" fill="#070707"/>
  <g transform="translate(-28 0)">
  <ellipse cx="458" cy="450" rx="235" ry="560" fill="url(#mole)"/>
  <g filter="url(#brilho)" stroke="{osso}" stroke-width="3" stroke-linejoin="round" stroke-opacity=".85">
    <path d="{femur}" fill="url(#g)"/>
    <path d="{tibia}" fill="url(#g)"/>
    <path d="{fibula}" fill="url(#g)" stroke-width="2.5"/>
  </g>
  <path d="{canal_f}" fill="#070707" opacity=".28"/>
  <path d="{canal_t}" fill="#070707" opacity=".28"/>
  <ellipse cx="451" cy="368" rx="54" ry="46" fill="none" stroke="{osso}" stroke-width="2" opacity=".2"/>
  <g fill="{t}" stroke="{t}" stroke-width="2" stroke-linejoin="round" filter="url(#brilho)">
    <path d="M341 386 L318 404 L345 410 Z"/>
    <path d="M339 438 L316 446 L339 455 Z"/>
    <path d="M567 446 L588 440 L572 460 Z"/>
  </g>
  <g fill="none" stroke="{t}" stroke-width="5" stroke-linecap="round" filter="url(#brilho)">
    <path d="M360 419 C388 426 420 424 434 411"/>
    <path d="M355 431 C382 428 412 428 433 431"/>
  </g>
  </g>
  <rect width="{w}" height="{h}" fill="url(#fade)"/>
</svg>"""


FOTOS_SVG = {"joelho": svg_joelho}


def svg_limiar(w=820, h=330):
    """Bartholdy 2017: ganho de forca do quadriceps de 30-40% e o necessario
    para melhora provavel da dor e da funcao na artrose de joelho."""
    x0, larg, y, alt = 70, 680, 130, 70
    px = lambda v: x0 + larg * v / 50.0
    out = [f'<rect x="{x0}" y="{y}" width="{px(30)-x0:.1f}" height="{alt}" fill="{C["ember"]}"/>',
           f'<rect x="{px(30):.1f}" y="{y}" width="{px(40)-px(30):.1f}" height="{alt}" fill="{C["orange"]}"/>',
           f'<rect x="{px(40):.1f}" y="{y}" width="{px(50)-px(40):.1f}" height="{alt}" fill="{C["orange2"]}"/>']
    for v in (0, 10, 20, 30, 40, 50):
        cor = C["white"] if v in (30, 40) else C["dim"]
        out.append(f'<text x="{px(v):.1f}" y="{y+alt+40}" fill="{cor}" font-family="Mono" '
                   f'font-size="24" text-anchor="middle">{v}%</text>')
    out.append(f'<text x="{(x0+px(30))/2:.1f}" y="{y-24}" fill="{C["muted"]}" font-family="Mono" '
               f'font-size="21" letter-spacing="1" text-anchor="middle">MELHORA POUCO PROVÁVEL</text>')
    out.append(f'<text x="{(px(30)+px(50))/2:.1f}" y="{y-24}" fill="{C["orange"]}" font-family="Mono" '
               f'font-size="21" letter-spacing="1" text-anchor="middle">A DOR RESPONDE</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="{x0}" y="40" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">GANHO DE FORÇA DO QUADRÍCEPS</text>
  {"".join(out)}
  <text x="{x0}" y="{h-12}" fill="{C['white']}" font-family="Archivo" font-weight="800"
        font-size="30">A meta: 30% a 40% mais forte.</text>
</svg>'''


GRAPHICS["limiar"] = svg_limiar


def svg_quedas(w=820, h=430):
    """Moreland 2004: com pernas fracas, a chance de cair quase dobra
    (OR 1,76). Comparacao direta: pernas fortes x pernas fracas."""
    base, esc, bw = 330, 120.0, 210
    barras = [("PERNAS FORTES", 1.0, 150, False, "1×"),
              ("PERNAS FRACAS", 1.76, 460, True, "1,8×")]
    out = []
    for rot, v, x, destaque, txt in barras:
        alt = v * esc
        cor = C["orange"] if destaque else C["ember"]
        out.append(f'<rect x="{x}" y="{base-alt:.0f}" width="{bw}" height="{alt:.0f}" fill="{cor}"/>')
        cv = C["white"] if destaque else C["muted"]
        out.append(f'<text x="{x+bw/2}" y="{base-alt-22:.0f}" fill="{cv}" font-family="Archivo" '
                   f'font-weight="800" font-size="56" text-anchor="middle">{txt}</text>')
        out.append(f'<text x="{x+bw/2}" y="{base+44}" fill="{cv}" font-family="Mono" '
                   f'font-size="24" letter-spacing="2" text-anchor="middle">{rot}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <line x1="110" y1="{base}" x2="{w-110}" y2="{base}" stroke="{C['line']}" stroke-width="2"/>
  {"".join(out)}
  <text x="{w/2}" y="{h-8}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2" text-anchor="middle">CHANCE DE CAIR</text>
</svg>'''


GRAPHICS["quedas"] = svg_quedas


def svg_quadril(w=680, h=880):
    """Quadril de frente, como numa radiografia, com fratura do colo do femur
    marcada na cor do ciclo. Desenho original para capa (slot 680x880)."""
    t = C["orange"]
    osso = "#DCD7E8"
    asa = ("M300 132 C360 66 500 44 588 74 C618 86 628 122 610 152 C590 192 560 232 520 270 "
           "C496 294 470 310 448 316 C418 320 380 314 350 300 C320 282 300 252 292 212 "
           "C286 178 288 150 300 132 Z")
    ramo = ("M338 352 C306 420 262 468 222 480 C198 490 188 522 210 542 C252 562 304 524 336 470 "
            "C350 440 356 400 352 370 Z")
    femur = ("M382 398 C400 442 430 472 452 500 C442 540 430 560 448 582 C456 604 452 660 452 880 "
             "L542 880 C542 700 550 600 562 542 C578 502 598 470 592 430 C588 404 562 394 540 400 "
             "C510 406 482 400 464 388 Z")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{osso}" stop-opacity=".5"/>
      <stop offset=".5" stop-color="{osso}" stop-opacity=".2"/>
      <stop offset="1" stop-color="{osso}" stop-opacity=".5"/>
    </linearGradient>
    <radialGradient id="mole" cx="62%" cy="50%" r="50%">
      <stop offset="0" stop-color="#25222E" stop-opacity="1"/>
      <stop offset="1" stop-color="#070707" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#070707" stop-opacity="1"/>
      <stop offset=".14" stop-color="#070707" stop-opacity="0"/>
      <stop offset=".84" stop-color="#070707" stop-opacity="0"/>
      <stop offset="1" stop-color="#070707" stop-opacity="1"/>
    </linearGradient>
    <filter id="brilho" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect width="{w}" height="{h}" fill="#070707"/>
  <ellipse cx="430" cy="440" rx="270" ry="560" fill="url(#mole)"/>
  <g filter="url(#brilho)" stroke="{osso}" stroke-width="3" stroke-linejoin="round" stroke-opacity=".85">
    <path d="{asa}" fill="url(#g)"/>
    <path d="{ramo}" fill="url(#g)"/>
    <path d="{femur}" fill="url(#g)"/>
    <circle cx="420" cy="372" r="58" fill="#1E1C25" stroke="none"/>
    <circle cx="420" cy="372" r="58" fill="url(#g)"/>
  </g>
  <ellipse cx="262" cy="490" rx="34" ry="22" fill="#070707" opacity=".55"/>
  <path d="M356 352 A66 66 0 0 1 486 352" fill="none" stroke="{osso}" stroke-width="3" opacity=".55"/>
  <path d="M488 520 C492 620 494 740 494 880" fill="none" stroke="#070707" stroke-width="34" opacity=".25"/>
  <g fill="none" stroke="{t}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" filter="url(#brilho)">
    <path d="M472 390 L460 410 L474 424 L454 444 L466 458 L448 478"/>
  </g>
  <rect width="{w}" height="{h}" fill="url(#fade)"/>
</svg>"""


FOTOS_SVG["quadril"] = svg_quadril


def svg_combinacao(w=820, h=470):
    """Cochrane 2019 (Sherrington): reducao na taxa de quedas por tipo de
    exercicio. Combinado (equilibrio + funcional + forca) -34%; equilibrio e
    funcional -24%; tai chi -19%."""
    x0, esc = 40, 15.0
    barras = [("FORÇA + EQUILÍBRIO + FUNCIONAL", 34, True),
              ("EQUILÍBRIO E FUNCIONAL", 24, False),
              ("TAI CHI", 19, False)]
    out = []
    y = 40
    for rot, v, destaque in barras:
        cv = C["white"] if destaque else C["muted"]
        out.append(f'<text x="{x0}" y="{y}" fill="{cv}" font-family="Mono" font-size="23" '
                   f'letter-spacing="2">{rot}</text>')
        larg = v * esc
        cor = C["orange"] if destaque else C["ember"]
        out.append(f'<rect x="{x0}" y="{y+18}" width="{larg:.0f}" height="66" fill="{cor}"/>')
        out.append(f'<text x="{x0+larg+20:.0f}" y="{y+72}" fill="{cv}" font-family="Archivo" '
                   f'font-weight="800" font-size="58">\u2212{v}%</text>')
        y += 140
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <text x="{x0}" y="{h-10}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">REDUÇÃO NO NÚMERO DE QUEDAS</text>
</svg>'''


GRAPHICS["combinacao"] = svg_combinacao


def svg_semanaqueda(w=820, h=440):
    """Uma semana possivel contra quedas: forca 2x (Borde 2015), equilibrio
    desafiado em quase todos os dias e mais de 3 h na semana (Sherrington 2017),
    pelo menos 3 sessoes (diretriz mundial 2022)."""
    dias = ["SEG", "TER", "QUA", "QUI", "SEX", "SAB", "DOM"]
    minutos = ["60'", "15'", "60'", "15'", "60'", "", ""]
    linhas = [("FORÇA", {0, 4}, C["orange"]),
              ("EQUILÍBRIO", {0, 1, 2, 3, 4}, C["orange2"]),
              ("FUNCIONAL", {2}, C["ember"])]
    x0, rotw = 30, 200
    cel = (w - 20 - x0 - rotw) / 7.0
    out = []
    for i, d in enumerate(dias):
        x = x0 + rotw + i * cel
        out.append(f'<text x="{x+cel/2:.1f}" y="40" fill="{C["muted"]}" font-family="Mono" '
                   f'font-size="21" letter-spacing="1" text-anchor="middle">{d}</text>')
        out.append(f'<text x="{x+cel/2:.1f}" y="318" fill="{C["white"]}" font-family="Archivo" '
                   f'font-weight="800" font-size="30" text-anchor="middle">{minutos[i]}</text>')
    y = 64
    for rot, ativos, cor in linhas:
        out.append(f'<text x="{x0}" y="{y+42}" fill="{C["white"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2">{rot}</text>')
        for i in range(7):
            x = x0 + rotw + i * cel
            c = cor if i in ativos else C["line"]
            out.append(f'<rect x="{x+3:.1f}" y="{y}" width="{cel-6:.1f}" height="64" fill="{c}"/>')
        y += 76
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <line x1="{x0}" y1="350" x2="{w-20}" y2="350" stroke="{C['line']}" stroke-width="2"/>
  <text x="{x0}" y="410" fill="{C['white']}" font-family="Archivo" font-weight="800"
        font-size="36">3h30 na semana, em 5 dias.</text>
</svg>'''


GRAPHICS["semanaqueda"] = svg_semanaqueda


def svg_gestacao(w=820, h=600):
    """Prevett 2025 (Br J Sports Med): programas com musculacao na gestacao
    (90% junto com aerobico) reduziram a chance de hipertensao gestacional
    (OR 0,42), humor perinatal (0,48), diabetes gestacional (0,62) e bebe
    grande demais (macrossomia, 0,67)."""
    x0, esc = 40, 9.5
    barras = [("HIPERTENSÃO GESTACIONAL", 58, True),
              ("DEPRESSÃO E ANSIEDADE", 52, False),
              ("DIABETES GESTACIONAL", 38, False),
              ("BEBÊ GRANDE DEMAIS", 33, False)]
    out = []
    y = 40
    for rot, v, destaque in barras:
        cv = C["white"] if destaque else C["muted"]
        out.append(f'<text x="{x0}" y="{y}" fill="{cv}" font-family="Mono" font-size="23" '
                   f'letter-spacing="2">{rot}</text>')
        larg = v * esc
        cor = C["orange"] if destaque else C["ember"]
        out.append(f'<rect x="{x0}" y="{y+18}" width="{larg:.0f}" height="60" fill="{cor}"/>')
        out.append(f'<text x="{x0+larg+20:.0f}" y="{y+68}" fill="{cv}" font-family="Archivo" '
                   f'font-weight="800" font-size="54">−{v}%</text>')
        y += 132
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <text x="{x0}" y="{h-10}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">REDUÇÃO NA CHANCE DE CADA PROBLEMA</text>
</svg>'''


GRAPHICS["gestacao"] = svg_gestacao


def svg_trimestres(w=820, h=560):
    """O que muda no treino em cada trimestre (orientacao pratica com base no
    ACOG 2020 e na diretriz canadense 2019)."""
    blocos = [("1º TRIMESTRE", ["Mantém a rotina de treino.",
                                "Ajusta o volume pelo enjoo e pelo cansaço."]),
              ("2º TRIMESTRE", ["Sai o deitado de barriga para cima:",
                                "banco inclinado, sentada ou em pé."]),
              ("3º TRIMESTRE", ["Mais apoio e estabilidade,",
                                "carga e amplitude que o corpo aceita."])]
    out = []
    y = 20
    for i, (rot, linhas) in enumerate(blocos):
        out.append(f'<rect x="20" y="{y}" width="10" height="150" fill="{C["orange"]}"/>')
        out.append(f'<text x="56" y="{y+40}" fill="{C["orange"]}" font-family="Mono" font-size="26" '
                   f'letter-spacing="3">{rot}</text>')
        for k, t in enumerate(linhas):
            out.append(f'<text x="56" y="{y+88+k*42}" fill="{C["white"]}" font-family="Archivo" '
                       f'font-weight="700" font-size="33">{t}</text>')
        y += 182
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
</svg>'''


GRAPHICS["trimestres"] = svg_trimestres


def svg_semanagestante(w=820, h=440):
    """Exemplo de semana dentro da diretriz canadense 2019: 150 min ou mais,
    em 3 dias ou mais, juntando musculacao e aerobico, e assoalho pelvico
    todos os dias."""
    dias = ["SEG", "TER", "QUA", "QUI", "SEX", "SAB", "DOM"]
    minutos = ["40'", "30'", "40'", "30'", "40'", "", ""]
    linhas = [("MUSCULAÇÃO", {0, 2, 4}, C["orange"]),
              ("AERÓBICO", {1, 3}, C["orange2"]),
              ("ASSOALHO", {0, 1, 2, 3, 4, 5, 6}, C["ember"])]
    x0, rotw = 30, 200
    cel = (w - 20 - x0 - rotw) / 7.0
    out = []
    for i, d in enumerate(dias):
        x = x0 + rotw + i * cel
        out.append(f'<text x="{x+cel/2:.1f}" y="40" fill="{C["muted"]}" font-family="Mono" '
                   f'font-size="21" letter-spacing="1" text-anchor="middle">{d}</text>')
        out.append(f'<text x="{x+cel/2:.1f}" y="318" fill="{C["white"]}" font-family="Archivo" '
                   f'font-weight="800" font-size="30" text-anchor="middle">{minutos[i]}</text>')
    y = 64
    for rot, ativos, cor in linhas:
        out.append(f'<text x="{x0}" y="{y+42}" fill="{C["white"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="2">{rot}</text>')
        for i in range(7):
            x = x0 + rotw + i * cel
            c = cor if i in ativos else C["line"]
            out.append(f'<rect x="{x+3:.1f}" y="{y}" width="{cel-6:.1f}" height="64" fill="{c}"/>')
        y += 76
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <line x1="{x0}" y1="350" x2="{w-20}" y2="350" stroke="{C['line']}" stroke-width="2"/>
  <text x="{x0}" y="410" fill="{C['white']}" font-family="Archivo" font-weight="800"
        font-size="36">3 horas na semana, em 5 dias.</text>
</svg>'''


GRAPHICS["semanagestante"] = svg_semanagestante



def svg_disco(w=820, h=500):
    """Brinjikji 2015 (AJNR): desgaste de disco em pessoas SEM dor lombar.
    37% aos 20 anos, 96% aos 80. Duas barras, leitura direta."""
    base, esc, bw = 380, 2.7, 230
    barras = [("20 ANOS", 37, 140, False), ("80 ANOS", 96, 450, True)]
    out = []
    for rot, v, x, destaque in barras:
        alt = v * esc
        cor = C["orange"] if destaque else C["ember"]
        cv = C["white"] if destaque else C["muted"]
        out.append(f'<rect x="{x}" y="{base-alt:.0f}" width="{bw}" height="{alt:.0f}" fill="{cor}"/>')
        out.append(f'<text x="{x+bw/2}" y="{base-alt-22:.0f}" fill="{cv}" font-family="Archivo" '
                   f'font-weight="800" font-size="64" text-anchor="middle">{v}%</text>')
        out.append(f'<text x="{x+bw/2}" y="{base+46}" fill="{cv}" font-family="Mono" '
                   f'font-size="26" letter-spacing="2" text-anchor="middle">{rot}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <line x1="100" y1="{base}" x2="{w-100}" y2="{base}" stroke="{C['line']}" stroke-width="2"/>
  {"".join(out)}
  <text x="{w/2}" y="{h-8}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2" text-anchor="middle">TÊM DESGASTE NO DISCO, MESMO SEM DOR</text>
</svg>'''


GRAPHICS["disco"] = svg_disco


def svg_escaladedor(w=820, h=380):
    """Hayden 2021 (Cochrane, 249 ensaios): exercicio reduziu a dor lombar
    cronica em cerca de 15 pontos numa escala de 0 a 100."""
    x0, x1, y = 40, 780, 210
    larg = x1 - x0
    out = [f'<rect x="{x0}" y="{y}" width="{larg}" height="34" fill="{C["line"]}"/>',
           f'<rect x="{x0}" y="{y}" width="{larg*0.15:.0f}" height="34" fill="{C["orange"]}"/>']
    for v in range(0, 101, 10):
        xx = x0 + larg * v / 100
        out.append(f'<line x1="{xx:.0f}" y1="{y+40}" x2="{xx:.0f}" y2="{y+52}" stroke="{C["dim"]}" stroke-width="2"/>')
        if v % 50 == 0:
            out.append(f'<text x="{xx:.0f}" y="{y+84}" fill="{C["muted"]}" font-family="Mono" font-size="22" '
                       f'text-anchor="middle">{v}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="{x0}" y="120" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="120">−15</text>
  <text x="{x0+300}" y="80" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="32">pontos de dor</text>
  <text x="{x0+300}" y="120" fill="{C['muted']}" font-family="Archivo" font-weight="700"
        font-size="32">numa escala de 0 a 100</text>
  {"".join(out)}
  <text x="{x0}" y="{h-10}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">ESCALA DE DOR</text>
</svg>'''


GRAPHICS["escaladedor"] = svg_escaladedor


def svg_musculos(w=820, h=544):
    """Os musculos que sustentam a lombar e os exercicios que os fortalecem.
    Tres linhas: grupo muscular -> exercicios -> o que ele faz."""
    linhas = [("LOMBAR · ERETORES E MULTÍFIDOS", "Extensão lombar e terra", "a musculatura ao lado da coluna"),
              ("ABDOMINAIS E OBLÍQUOS", "Prancha e prancha lateral", "a cinta natural do tronco"),
              ("GLÚTEOS", "Ponte e agachamento", "a base que sustenta o quadril")]
    out = []
    for i, (rot, ex, papel) in enumerate(linhas):
        y = 4 + i * 180
        out.append(f'<rect x="0" y="{y}" width="{w}" height="164" fill="{C["panel"]}"/>')
        out.append(f'<rect x="0" y="{y}" width="8" height="164" fill="{C["orange"]}"/>')
        out.append(f'<text x="44" y="{y+44}" fill="{C["muted"]}" font-family="Mono" font-size="24" '
                   f'letter-spacing="2">{rot}</text>')
        out.append(f'<text x="44" y="{y+98}" fill="{C["orange"]}" font-family="Archivo" font-weight="800" '
                   f'font-size="50">{ex}</text>')
        out.append(f'<text x="44" y="{y+140}" fill="{C["white"]}" font-family="Archivo" font-weight="700" '
                   f'font-size="30">{papel}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
</svg>'''


GRAPHICS["musculos"] = svg_musculos


def svg_prevencao(w=820, h=400):
    """Steffens 2016 (JAMA Intern Med, 21 ensaios, >30 mil pessoas): quem fez
    exercicio teve 35% menos chance de ter uma crise de dor lombar.
    Um numero so, leitura direta."""
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="40" y="190" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="190">−35%</text>
  <text x="40" y="268" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">de chance de ter uma crise</text>
  <text x="40" y="318" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">de dor lombar, em quem treina</text>
  <text x="40" y="{h-10}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">21 ESTUDOS · MAIS DE 30 MIL PESSOAS</text>
</svg>'''


GRAPHICS["prevencao"] = svg_prevencao


def svg_umem4(w=820, h=470):
    """Gordon 2018 (JAMA Psychiatry, 33 ensaios, 1.877 pessoas): numero
    necessario para tratar = 4. A cada 4 pessoas que fizeram musculacao,
    1 teve melhora dos sintomas de depressao que nao teria sem o treino."""
    out = []
    for i in range(4):
        cx = 120 + i * 190
        cor = C["orange"] if i == 0 else C["line"]
        out.append(f'<circle cx="{cx}" cy="70" r="40" fill="{cor}"/>')
        out.append(f'<path d="M{cx-62},250 L{cx-62},170 Q{cx-62},122 {cx-14},122 L{cx+14},122 '
                   f'Q{cx+62},122 {cx+62},170 L{cx+62},250 Z" fill="{cor}"/>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
  <text x="40" y="380" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="96">1 em cada 4</text>
  <text x="40" y="{h-14}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">MELHORARAM POR CAUSA DO TREINO</text>
</svg>'''


GRAPHICS["umem4"] = svg_umem4


def svg_semana3(w=820, h=420):
    """Gordon 2018: 3 treinos por semana foi a frequencia mais usada nos
    ensaios de musculacao para depressao. OMS 2020: pelo menos 2."""
    dias = ["S", "T", "Q", "Q", "S", "S", "D"]
    treino = {0, 2, 4}
    out = []
    for i, d in enumerate(dias):
        x = 20 + i * 112
        on = i in treino
        out.append(f'<rect x="{x}" y="180" width="96" height="120" rx="6" '
                   f'fill="{C["orange"] if on else C["panel"]}"/>')
        out.append(f'<text x="{x+48}" y="258" fill="{C["black"] if on else C["dim"]}" font-family="Archivo" '
                   f'font-weight="800" font-size="44" text-anchor="middle">{d}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="20" y="130" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="120">3x</text>
  <text x="230" y="92" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="36">por semana</text>
  <text x="230" y="134" fill="{C['muted']}" font-family="Archivo" font-weight="700"
        font-size="30">o mais usado nos estudos</text>
  {"".join(out)}
  <text x="20" y="{h-14}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">EXEMPLO: SEGUNDA, QUARTA E SEXTA</text>
</svg>'''


GRAPHICS["semana3"] = svg_semana3


def svg_dezesseis(w=820, h=380):
    """Gordon 2018: os programas de musculacao para depressao duraram em
    media 16 semanas (de 6 a 52)."""
    out = []
    for i in range(16):
        x = 20 + i * 49
        out.append(f'<rect x="{x}" y="220" width="40" height="64" rx="4" fill="{C["orange"]}"/>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="20" y="150" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="150">16</text>
  <text x="230" y="98" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">semanas</text>
  <text x="230" y="146" fill="{C['muted']}" font-family="Archivo" font-weight="700"
        font-size="32">cerca de 4 meses de treino</text>
  {"".join(out)}
  <text x="20" y="{h-14}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">DURAÇÃO MÉDIA DOS PROGRAMAS</text>
</svg>'''


GRAPHICS["dezesseis"] = svg_dezesseis


def svg_semperda(w=820, h=400):
    """Sardeli 2018 (Nutrients, 6 ensaios): somar musculacao a dieta evitou
    93% da perda de massa magra causada pela dieta em idosos com obesidade."""
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="40" y="190" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="190">93%</text>
  <text x="40" y="268" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">menos perda de músculo</text>
  <text x="40" y="318" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">quando a dieta vem com musculação</text>
  <text x="40" y="{h-10}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">DIETA + MUSCULAÇÃO × SÓ DIETA</text>
</svg>'''


GRAPHICS["semperda"] = svg_semperda


def svg_massamagra(w=820, h=500):
    """Villareal 2017 (NEJM): todos perderam 9% do peso em 6 meses.
    Massa magra perdida: aerobio 5%, musculacao 2%."""
    base, esc, bw = 380, 52, 230
    barras = [("AERÓBIO", 5, 140, False), ("MUSCULAÇÃO", 2, 450, True)]
    out = []
    for rot, v, x, destaque in barras:
        alt = v * esc
        cor = C["orange"] if destaque else C["ember"]
        cv = C["white"] if destaque else C["muted"]
        out.append(f'<rect x="{x}" y="{base-alt:.0f}" width="{bw}" height="{alt:.0f}" fill="{cor}"/>')
        out.append(f'<text x="{x+bw/2}" y="{base-alt-22:.0f}" fill="{cv}" font-family="Archivo" '
                   f'font-weight="800" font-size="64" text-anchor="middle">−{v}%</text>')
        out.append(f'<text x="{x+bw/2}" y="{base+46}" fill="{cv}" font-family="Mono" '
                   f'font-size="26" letter-spacing="2" text-anchor="middle">{rot}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <line x1="100" y1="{base}" x2="{w-100}" y2="{base}" stroke="{C['line']}" stroke-width="2"/>
  {"".join(out)}
  <text x="{w/2}" y="{h-8}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2" text-anchor="middle">PERDA DE MÚSCULO EM 6 MESES</text>
</svg>'''


GRAPHICS["massamagra"] = svg_massamagra


def svg_vinteum(w=820, h=400):
    """Villareal 2017 (NEJM): o teste de desempenho fisico (tarefas do dia a
    dia: levantar da cadeira, subir escada, caminhar, equilibrio) melhorou
    21% com musculacao + aerobio, contra 14% com cada um sozinho."""
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="40" y="190" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="190">+21%</text>
  <text x="40" y="268" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">de melhora nas tarefas</text>
  <text x="40" y="318" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">do dia a dia</text>
  <text x="40" y="{h-10}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">LEVANTAR DA CADEIRA · SUBIR ESCADA · CAMINHAR</text>
</svg>'''


GRAPHICS["vinteum"] = svg_vinteum


def svg_cincokg(w=820, h=400):
    """Lopez 2022 (Obes Rev, 114 ensaios): musculacao somada a dieta reduziu
    em media 5,3 kg de gordura, com a massa magra mantida."""
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  <text x="40" y="190" fill="{C['orange']}" font-family="Archivo" font-weight="800"
        font-size="190">−5,3 kg</text>
  <text x="40" y="268" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">de gordura, em média</text>
  <text x="40" y="318" fill="{C['white']}" font-family="Archivo" font-weight="700"
        font-size="40">sem perder músculo</text>
  <text x="40" y="{h-10}" fill="{C['dim']}" font-family="Mono" font-size="21"
        letter-spacing="2">114 ESTUDOS · MAIS DE 4 MIL PESSOAS</text>
</svg>'''


GRAPHICS["cincokg"] = svg_cincokg


def svg_temas2026(w=820, h=640):
    """Retrospectiva 2026: os 10 grupos especiais do ano, cada um na cor do
    seu ciclo."""
    temas = [("01–03", "Hipertensão", "laranja"),
             ("04–06", "Sarcopenia e canetas", "verde"),
             ("07–09", "Diabetes tipo 2", "azul"),
             ("10–12", "Menopausa", "amarelo"),
             ("13–15", "Artrose", "roxo"),
             ("16–18", "Quedas em idosos", "laranja"),
             ("19–21", "Gravidez", "verde"),
             ("22–24", "Dor lombar", "vinho"),
             ("25–27", "Ansiedade e depressão", "azul"),
             ("28–30", "Obesidade", "roxo")]
    out = []
    for n, (ed, nome, cor) in enumerate(temas):
        y = 10 + n * 62
        out.append(f'<rect x="0" y="{y}" width="10" height="46" fill="{PALETAS[cor]["orange"]}"/>')
        out.append(f'<text x="34" y="{y+33}" fill="{C["dim"]}" font-family="Mono" '
                   f'font-size="22" letter-spacing="1">{ed}</text>')
        out.append(f'<text x="150" y="{y+34}" fill="{C["white"]}" font-family="Archivo" '
                   f'font-weight="700" font-size="32">{nome}</text>')
    return f'''<svg viewBox="0 0 {w} {h}" width="100%">
  {"".join(out)}
</svg>'''


GRAPHICS["temas2026"] = svg_temas2026
