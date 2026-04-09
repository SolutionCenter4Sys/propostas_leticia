# -*- coding: utf-8 -*-
"""
PPT UNIFICADO — Proposta Zurich QA Platform
Proposta 1: Setup Selenium Grid + Quality Gateway
Proposta 2: POC Testes de Carga + Capacity Planning
Data: 06/04/2026  |  Nova visão pós-reunião 01/04/2026
"""
import sys, os, glob, io
sys.stdout.reconfigure(encoding='utf-8')

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

# ─── PALETA ──────────────────────────────────────────────────
BG_MAIN   = RGBColor(0x22, 0x22, 0x39)
BG_HEADER = RGBColor(0x1A, 0x1A, 0x2E)
BG_CARD   = RGBColor(0x2E, 0x2E, 0x50)
BG_MID    = RGBColor(0x38, 0x38, 0x5E)
ORANGE    = RGBColor(0xFF, 0x53, 0x15)
MINT      = RGBColor(0x89, 0xBA, 0xB1)
VANILLA   = RGBColor(0xFF, 0xE2, 0xA9)
WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
GRAY_DIM  = RGBColor(0x66, 0x66, 0x77)
GRAY_WM   = RGBColor(0x88, 0x88, 0x88)

FONT  = "Calibri"
TOTAL = 18

BASE  = os.path.join(os.path.expanduser('~'), 'Desktop', 'Propostas Leticia')
OUT   = os.path.join(BASE, 'APRESENTACOES', 'ZURICH',
                     'Zurich_QA_Platform_Proposta_Unificada_20260406.pptx')

def get_logo():
    refs = glob.glob(os.path.join(BASE, '**', '*.pptx'), recursive=True)
    for ref in refs:
        try:
            prs = Presentation(ref)
            for slide in list(prs.slides)[:3]:
                for shape in slide.shapes:
                    if shape.shape_type == 13:
                        return shape.image.blob, shape.image.ext
        except: pass
    return None, None

LOGO_BLOB, LOGO_EXT = get_logo()

# ─── HELPERS ─────────────────────────────────────────────────
def new_prs():
    p = Presentation()
    p.slide_width  = Inches(13.33)
    p.slide_height = Inches(7.50)
    return p

def blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])

def box(slide, l, t, w, h, fill):
    s = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb = fill
    s.line.fill.background()
    return s

def txt(slide, text, l, t, w, h,
        sz=10, bold=False, color=WHITE, align=PP_ALIGN.LEFT, italic=False):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    for i, line in enumerate(str(text).split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = line
        r.font.name = FONT; r.font.size = Pt(sz)
        r.font.bold = bold; r.font.italic = italic
        r.font.color.rgb = color
    return tb

def logo(slide):
    if LOGO_BLOB:
        slide.shapes.add_picture(io.BytesIO(LOGO_BLOB),
            Inches(0.55), Inches(0.20), Inches(1.55), Inches(0.45))
    else:
        txt(slide, "FOURSYS", 0.55, 0.20, 1.55, 0.40, sz=14, bold=True, color=ORANGE)

def wm(slide):
    txt(slide, "powered by solution center",
        9.73, 7.12, 3.40, 0.30, sz=8, color=GRAY_WM, italic=True, align=PP_ALIGN.RIGHT)

def header(slide, num, title, subtitle, tag_text=None, tag_color=MINT):
    box(slide, 0, 0, 13.33, 7.50, BG_MAIN)
    box(slide, 0, 0, 13.33, 1.00, BG_HEADER)
    box(slide, 0, 1.00, 13.33, 0.04, ORANGE)
    logo(slide)
    txt(slide, title,    2.4, 0.12, 8.0, 0.50, sz=20, bold=True,  color=WHITE)
    txt(slide, subtitle, 2.4, 0.62, 8.0, 0.30, sz=10, color=MINT)
    txt(slide, f"{num:02d} / {TOTAL}", 11.83, 0.22, 1.30, 0.30,
        sz=9, color=GRAY_DIM, align=PP_ALIGN.RIGHT)
    if tag_text:
        box(slide, 10.10, 0.68, 1.65, 0.26, tag_color)
        tc = BG_MAIN if tag_color in (MINT, VANILLA) else WHITE
        txt(slide, tag_text, 10.10, 0.69, 1.65, 0.24,
            sz=8, bold=True, color=tc, align=PP_ALIGN.CENTER)
    wm(slide)

def lpanel(slide, l, t, w, h, accent=MINT, dark=False):
    box(slide, l, t, w, h, BG_HEADER if dark else BG_CARD)
    box(slide, l, t, 0.07, h, accent)

def nbadge(slide, n, l, t, sz=0.42, bg=ORANGE):
    box(slide, l, t, sz, sz, bg)
    tc = BG_MAIN if bg in (VANILLA, MINT) else WHITE
    txt(slide, str(n), l, t, sz, sz, sz=12, bold=True, color=tc, align=PP_ALIGN.CENTER)

def divider(slide, l, t, w, color=ORANGE):
    box(slide, l, t, w, 0.04, color)

def sec_label(slide, text, l, t, bg=ORANGE):
    box(slide, l, t, 2.20, 0.32, bg)
    tc = BG_MAIN if bg in (VANILLA, MINT) else WHITE
    txt(slide, text, l, t, 2.20, 0.32, sz=9, bold=True, color=tc, align=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════
# SLIDE 01 — CAPA
# ═══════════════════════════════════════════════════════════
def s01_capa(prs):
    slide = blank(prs)
    box(slide, 0, 0, 13.33, 7.50, BG_HEADER)
    box(slide, 0, 0, 0.18, 7.50, ORANGE)
    box(slide, 0, 7.43, 13.33, 0.07, ORANGE)
    box(slide, 8.60, 0, 4.73, 7.50, BG_CARD)
    box(slide, 10.30, 0, 3.03, 7.50, BG_MAIN)
    logo(slide)
    box(slide, 0.50, 1.15, 4.00, 0.32, ORANGE)
    txt(slide, "Studio QA  ·  Proposta Comercial  ·  2026",
        0.50, 1.15, 4.00, 0.32, sz=9, bold=True, color=WHITE)
    txt(slide, "Plataforma de QA\nZurich Insurance",
        0.50, 1.65, 8.10, 2.10, sz=42, bold=True, color=WHITE)
    box(slide, 0.50, 3.85, 1.60, 0.06, ORANGE)
    txt(slide, "Configuração, integração e capacitação — squads com autonomia.",
        0.50, 4.00, 8.00, 0.42, sz=13, color=MINT)
    box(slide, 0.50, 4.72, 7.60, 2.38, BG_CARD)
    box(slide, 0.50, 4.72, 7.60, 0.06, ORANGE)
    propostas = [
        ("P1", MINT,   "Setup do Selenium Grid",
                       "Configuração, integração DevOps + SonarQube e capacitação"),
        ("P2", ORANGE, "POC Testes de Carga",
                       "Estrutura mínima k6 + capacity planning — time Zurich opera"),
    ]
    for i, (lbl, ac, title, desc) in enumerate(propostas):
        y = 4.90 + i * 1.00
        box(slide, 0.70, y, 0.45, 0.45, ac)
        tc = BG_MAIN if ac == MINT else WHITE
        txt(slide, lbl, 0.70, y, 0.45, 0.45, sz=10, bold=True, color=tc, align=PP_ALIGN.CENTER)
        txt(slide, title, 1.30, y+0.02, 6.65, 0.28, sz=12, bold=True, color=WHITE)
        txt(slide, desc,  1.30, y+0.35, 6.65, 0.28, sz=9, color=MINT)
    meta = [
        ("Cliente",       "Zurich Insurance Group"),
        ("Elaborado por", "Foursys — Studio QA"),
        ("Data",          "06 de Abril de 2026"),
        ("Validade",      "Estimativa ±15% — válida por 15 dias"),
    ]
    for i, (lb, v) in enumerate(meta):
        y = 6.12 + i * 0.28
        txt(slide, lb+":", 0.70, y, 1.70, 0.26, sz=8, bold=True, color=MINT)
        txt(slide, v,      2.45, y, 5.50, 0.26, sz=8, color=WHITE)
    wm(slide)

# ═══════════════════════════════════════════════════════════
# SLIDE 02 — AGENDA
# ═══════════════════════════════════════════════════════════
def s02_agenda(prs):
    slide = blank(prs)
    header(slide, 2, "Agenda", "Estrutura da apresentação")
    items = [
        (MINT,   "01–04", "Contexto e Posicionamento",
                          "Diagnóstico, nossa abordagem e visão geral das duas propostas"),
        (MINT,   "05–09", "Proposta 1 — Selenium Grid",
                          "Objetivo, arquitetura, entregas, fases e investimento"),
        (ORANGE, "10–14", "Proposta 2 — POC de Carga",
                          "Objetivo, arquitetura, entregas, fases e investimento"),
        (VANILLA,"15–17", "Visão Integrada e Próximos Passos",
                          "Roadmap, fora de escopo e encaminhamentos para segunda"),
    ]
    for i, (ac, slides_range, title, desc) in enumerate(items):
        y = 1.25 + i * 1.35
        box(slide, 0.55, y, 12.20, 1.18, BG_CARD)
        box(slide, 0.55, y, 0.07, 1.18, ac)
        tc = BG_MAIN if ac == VANILLA else BG_MAIN if ac == MINT else WHITE
        box(slide, 0.75, y+0.34, 0.90, 0.50, ac)
        txt(slide, slides_range, 0.75, y+0.34, 0.90, 0.50,
            sz=9, bold=True, color=tc, align=PP_ALIGN.CENTER)
        txt(slide, title, 1.80, y+0.18, 10.70, 0.38, sz=15, bold=True, color=WHITE)
        txt(slide, desc,  1.80, y+0.68, 10.70, 0.32, sz=10, color=MINT)

# ═══════════════════════════════════════════════════════════
# SLIDE 03 — CONTEXTO E DIAGNÓSTICO
# ═══════════════════════════════════════════════════════════
def s03_contexto(prs):
    slide = blank(prs)
    header(slide, 3, "Contexto e Diagnóstico",
           "O que entendemos sobre o momento Zurich — reunião 01/04/2026")
    items_l = [
        ("Infraestrutura",
         "VMs Azure em uso\nSem AKS no momento\nEsteira CI/CD madura no Azure DevOps"),
        ("Execução Atual",
         "Deploy híbrido: manual + automatizado\nSelenium em execução nas VMs\nSonarQube em implantação pelo time interno"),
        ("Objetivo Estratégico",
         "Transformar QA em Gateway de Qualidade\nPadronizar processo para todas as squads\nDar autonomia aos times — sem dependência de Foursys"),
    ]
    items_r = [
        ("Desafio 1",
         "QA ainda não é bloqueador de deploy\nFalta critério formal de aceite (Quality Gate)"),
        ("Desafio 2",
         "Volumetria de testes desconhecida\nSem baseline para decisão de capacity"),
        ("Desafio 3",
         "Squads sem modelo padronizado\nScripts e processos descentralizados"),
    ]
    lpanel(slide, 0.55, 1.12, 5.90, 5.90, accent=MINT)
    txt(slide, "Cenário Atual", 0.75, 1.22, 5.55, 0.35, sz=13, bold=True, color=MINT)
    for i, (title, desc) in enumerate(items_l):
        y = 1.68 + i * 1.72
        box(slide, 0.75, y, 5.55, 1.55, BG_MID)
        txt(slide, title, 0.92, y+0.10, 5.22, 0.28, sz=10, bold=True, color=MINT)
        txt(slide, desc,  0.92, y+0.44, 5.22, 0.90, sz=9.5, color=WHITE)

    lpanel(slide, 7.10, 1.12, 5.70, 5.90, accent=ORANGE, dark=True)
    txt(slide, "Principais Desafios", 7.30, 1.22, 5.30, 0.35, sz=13, bold=True, color=ORANGE)
    for i, (title, desc) in enumerate(items_r):
        y = 1.68 + i * 1.72
        box(slide, 7.30, y, 5.30, 1.55, BG_MID)
        box(slide, 7.30, y, 0.05, 1.55, ORANGE)
        txt(slide, title, 7.50, y+0.10, 4.95, 0.28, sz=10, bold=True, color=ORANGE)
        txt(slide, desc,  7.50, y+0.44, 4.95, 0.90, sz=9.5, color=WHITE)

# ═══════════════════════════════════════════════════════════
# SLIDE 04 — NOSSA ABORDAGEM
# ═══════════════════════════════════════════════════════════
def s04_abordagem(prs):
    slide = blank(prs)
    header(slide, 4, "Nossa Abordagem",
           "Foursys configura e capacita — Zurich opera com autonomia")
    box(slide, 1.00, 1.12, 11.30, 1.22, BG_CARD)
    box(slide, 1.00, 1.12, 11.30, 0.06, ORANGE)
    txt(slide, "\"Vocês têm o carro, a garagem e o combustível.\nA Foursys ensina a ligar, engata a primeira e mostra o caminho.\"",
        1.20, 1.22, 10.90, 0.95, sz=15, bold=False, color=WHITE, italic=True)
    pilares = [
        (MINT,   "Configurar",
                 "Setup completo da plataforma:\nSelenium Grid + k6 nas VMs Zurich",
                 "Foursys lidera"),
        (ORANGE, "Integrar",
                 "Conexão com Azure DevOps,\nSonarQube e Azure Monitor",
                 "Foursys + Zurich"),
        (VANILLA,"Padronizar",
                 "Templates de script e modelo\nreplicável por squad",
                 "Foursys entrega"),
        (MINT,   "Capacitar",
                 "Workshop prático + documentação\ntécnica de operação",
                 "Zurich opera"),
    ]
    for i, (ac, title, desc, resp) in enumerate(pilares):
        x = 0.55 + i * 3.20
        box(slide, x, 2.52, 3.00, 4.30, BG_CARD)
        box(slide, x, 2.52, 3.00, 0.06, ac)
        tc = BG_MAIN if ac in (MINT, VANILLA) else WHITE
        box(slide, x+0.20, 2.66, 2.60, 0.55, ac)
        txt(slide, title, x+0.20, 2.68, 2.60, 0.50,
            sz=13, bold=True, color=tc, align=PP_ALIGN.CENTER)
        txt(slide, desc, x+0.20, 3.35, 2.60, 1.20, sz=10, color=WHITE)
        divider(slide, x+0.20, 4.65, 2.60, GRAY_DIM)
        txt(slide, resp, x+0.20, 4.75, 2.60, 0.28,
            sz=9, bold=True, color=ac if ac != VANILLA else BG_MAIN)
        # O que NÃO é
        box(slide, x+0.20, 5.15, 2.60, 1.40, BG_HEADER)
        txt(slide, "Fora do escopo deste\nengajamento:",
            x+0.20, 5.22, 2.60, 0.38, sz=8, bold=True, color=ORANGE)
    fora = [
        "Escrever scripts das squads",
        "Executar ciclos completos de carga",
        "Sustentar a plataforma",
        "Escalar para K8s/AKS",
    ]
    xs2 = [0.75, 3.95, 7.15, 10.35]
    for i, (f, x) in enumerate(zip(fora, xs2)):
        txt(slide, f"✗  {f}", x, 5.65, 2.40, 0.80, sz=8.5, color=GRAY_DIM)

# ═══════════════════════════════════════════════════════════
# SLIDE 05 — VISÃO GERAL DAS DUAS PROPOSTAS
# ═══════════════════════════════════════════════════════════
def s05_visao_geral(prs):
    slide = blank(prs)
    header(slide, 5, "Visão Geral — Duas Propostas",
           "Podem ser contratadas em paralelo ou sequencialmente")
    # P1
    lpanel(slide, 0.55, 1.12, 5.85, 5.90, accent=MINT)
    sec_label(slide, "PROPOSTA 1", 0.75, 1.22, bg=MINT)
    txt(slide, "Setup do Selenium Grid\n+ Quality Gateway",
        0.75, 1.68, 5.50, 0.80, sz=16, bold=True, color=WHITE)
    divider(slide, 0.75, 2.55, 5.50, MINT)
    p1_items = [
        ("Arquitetura",    "Selenium Grid 4 centralizado nas VMs Zurich"),
        ("Integração",     "Azure DevOps + SonarQube como Quality Gate"),
        ("Padronização",   "Template de script replicável por squad"),
        ("Capacitação",    "Workshop prático + documentação de operação"),
        ("Prazo",          "4–7 semanas"),
        ("Esforço",        "160–280h"),
    ]
    for i, (label, value) in enumerate(p1_items):
        y = 2.68 + i * 0.55
        txt(slide, label+":", 0.75, y, 1.60, 0.42, sz=9, bold=True, color=MINT)
        txt(slide, value,     2.42, y, 3.80, 0.42, sz=9, color=WHITE)
    box(slide, 0.75, 5.88, 5.50, 0.90, BG_MID)
    txt(slide, "Entrega principal",
        0.95, 5.95, 5.15, 0.25, sz=9, bold=True, color=MINT)
    txt(slide, "Grid no ar · Pipeline funcionando\nTime treinado · Documentação entregue",
        0.95, 6.20, 5.15, 0.50, sz=9, color=WHITE)

    # P2
    lpanel(slide, 7.10, 1.12, 5.70, 5.90, accent=ORANGE, dark=True)
    sec_label(slide, "PROPOSTA 2", 7.30, 1.22, bg=ORANGE)
    txt(slide, "POC de Testes de Carga\n+ Capacity Planning",
        7.30, 1.68, 5.30, 0.80, sz=16, bold=True, color=WHITE)
    divider(slide, 7.30, 2.55, 5.30, ORANGE)
    p2_items = [
        ("Ferramenta",   "k6 (open source, integração nativa DevOps)"),
        ("Monitoramento","Azure Monitor + Grafana Dashboard"),
        ("Script piloto","1 fluxo crítico TIA — parametrizado"),
        ("Estrutura",    "Modelo mínimo replicável por squad"),
        ("Prazo",        "2–4 semanas"),
        ("Esforço",      "80–150h"),
    ]
    for i, (label, value) in enumerate(p2_items):
        y = 2.68 + i * 0.55
        txt(slide, label+":", 7.30, y, 1.60, 0.42, sz=9, bold=True, color=ORANGE)
        txt(slide, value,     8.97, y, 3.80, 0.42, sz=9, color=WHITE)
    box(slide, 7.30, 5.88, 5.30, 0.90, BG_MID)
    txt(slide, "Entrega principal",
        7.50, 5.95, 4.95, 0.25, sz=9, bold=True, color=ORANGE)
    txt(slide, "Ambiente pronto · Script piloto validado\nTime habilitado a executar sozinho",
        7.50, 6.20, 4.95, 0.50, sz=9, color=WHITE)

# ═══════════════════════════════════════════════════════════
# DIVIDER — PROPOSTA 1
# ═══════════════════════════════════════════════════════════
def s06_divider_p1(prs):
    slide = blank(prs)
    box(slide, 0, 0, 13.33, 7.50, BG_HEADER)
    box(slide, 0, 0, 0.18, 7.50, MINT)
    box(slide, 0, 7.43, 13.33, 0.07, MINT)
    logo(slide)
    box(slide, 0.55, 1.18, 3.00, 0.32, MINT)
    txt(slide, "Proposta 1 de 2", 0.55, 1.18, 3.00, 0.32,
        sz=9, bold=True, color=BG_MAIN, align=PP_ALIGN.CENTER)
    txt(slide, "Setup do\nSelenium Grid\n+ Quality Gateway",
        0.55, 1.72, 10.00, 3.20, sz=52, bold=True, color=WHITE)
    txt(slide, "Configuração, integração e capacitação — sem sustentação, sem operação.",
        0.55, 5.10, 10.00, 0.45, sz=14, color=MINT)
    txt(slide, "Slides 07 – 10", 0.55, 5.65, 3.00, 0.30, sz=10, color=GRAY_DIM)
    txt(slide, "06 / " + str(TOTAL), 11.83, 0.22, 1.30, 0.30,
        sz=9, color=GRAY_DIM, align=PP_ALIGN.RIGHT)
    wm(slide)

# ═══════════════════════════════════════════════════════════
# SLIDE 07 — P1: ARQUITETURA
# ═══════════════════════════════════════════════════════════
def s07_p1_arquitetura(prs):
    slide = blank(prs)
    header(slide, 7, "P1  ·  Arquitetura — Selenium Grid",
           "Grid 4 centralizado nas VMs Zurich + Quality Gateway no pipeline",
           tag_text="PROPOSTA 1", tag_color=MINT)

    # Arquitetura visual em camadas
    camadas = [
        (ORANGE,  "AZURE DEVOPS PIPELINE",
                  "Trigger: pull request / merge  ·  Executa suites via Grid  ·  Bloqueia por Quality Gate"),
        (MINT,    "SELENIUM GRID 4 — HUB (VM)",
                  "Gerencia sessões  ·  Distribui para nodes  ·  Suporta múltiplos browsers e squads"),
        (BG_MID,  "NODES (VMs)  ·  TIA  +  SINISTROS",
                  "Node 1: Chrome/Edge — TIA  ·  Node 2: Chrome/Edge — Sinistros  ·  Expansível para demais squads"),
        (VANILLA, "QUALITY GATEWAY",
                  "SonarQube: cobertura, code smells, bugs  ·  Critérios definidos com a Zurich no kickoff"),
    ]
    for i, (ac, title, desc) in enumerate(camadas):
        y = 1.20 + i * 1.45
        box(slide, 0.55, y, 12.20, 1.28, BG_CARD)
        box(slide, 0.55, y, 12.20, 0.05, ac)
        tc = BG_MAIN if ac in (MINT, VANILLA) else WHITE
        box(slide, 0.75, y+0.10, 3.30, 0.36, ac)
        txt(slide, title, 0.75, y+0.10, 3.30, 0.36,
            sz=9, bold=True, color=tc, align=PP_ALIGN.CENTER)
        txt(slide, desc, 4.20, y+0.18, 8.30, 0.88, sz=10, color=WHITE)
        if i < 3:
            txt(slide, "▼", 6.40, y+1.18, 0.80, 0.26, sz=11, color=ORANGE, align=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════
# SLIDE 08 — P1: ENTREGAS
# ═══════════════════════════════════════════════════════════
def s08_p1_entregas(prs):
    slide = blank(prs)
    header(slide, 8, "P1  ·  O que a Foursys Entrega",
           "Escopo fechado — cada item tem critério de aceite claro",
           tag_text="PROPOSTA 1", tag_color=MINT)

    entregas = [
        (MINT,   "Arquitetura documentada",
                 "Topologia Hub + Nodes, sizing das VMs, configuração de browsers e ambientes"),
        (MINT,   "Setup do Selenium Grid 4",
                 "Instalação, configuração e validação do Hub e Nodes nas VMs da Zurich"),
        (MINT,   "Pipeline YAML (Azure DevOps)",
                 "Template de execução: trigger, stages, relatório de resultados e Quality Gate"),
        (ORANGE, "Template de script padrão",
                 "1 script xUnit/nUnit modelo — padrão que as squads replicam de forma independente"),
        (ORANGE, "Integração com SonarQube",
                 "Quality Gate configurado: critérios de aceite definidos no kickoff com a Zurich"),
        (VANILLA,"Workshop de capacitação",
                 "1 sessão prática com o time Zurich: operar o Grid, adicionar node, debugar falhas"),
        (VANILLA,"Documentação técnica",
                 "Runbook de operação + guia de onboarding de nova squad ao Grid"),
    ]

    for i, (ac, title, desc) in enumerate(entregas):
        col = i % 2; row = i // 2
        x = 0.55 + col * 6.44
        y = 1.18 + row * 1.52
        box(slide, x, y, 6.20, 1.35, BG_CARD)
        box(slide, x, y, 0.07, 1.35, ac)
        nbadge(slide, f"0{i+1}", x+0.17, y+0.12, sz=0.42, bg=ac)
        txt(slide, title, x+0.75, y+0.12, 5.30, 0.30, sz=11, bold=True, color=WHITE)
        txt(slide, desc,  x+0.17, y+0.62, 5.88, 0.60, sz=9.5, color=MINT)

# ═══════════════════════════════════════════════════════════
# SLIDE 09 — P1: FASES
# ═══════════════════════════════════════════════════════════
def s09_p1_fases(prs):
    slide = blank(prs)
    header(slide, 9, "P1  ·  Fases e Cronograma",
           "Entrega sequencial em 4 fases — 4 a 7 semanas no total",
           tag_text="PROPOSTA 1", tag_color=MINT)

    fases = [
        (MINT,   "F1", "1–2 sem.", "Discovery\ne Arquitetura",
         "Kickoff · Topologia do Grid · Requisitos de rede · Acessos · Plano de implantação",
         "✓ Plano aprovado\n✓ Acessos mapeados"),
        (MINT,   "F2", "2–3 sem.", "Setup e\nIntegração",
         "Setup Hub + Nodes · Browsers · Pipeline YAML · Integração SonarQube · Validação",
         "✓ Grid no ar\n✓ Pipeline rodando"),
        (ORANGE, "F3", "1 sem.",  "Template e\nPadronização",
         "Script modelo xUnit/nUnit · Quality Gate configurado · Validação com TIA e Sinistros",
         "✓ Template entregue\n✓ Quality Gate ativo"),
        (VANILLA,"F4", "1 sem.",  "Handover e\nCapacitação",
         "Workshop prático com time Zurich · Documentação técnica · Operação assistida",
         "✓ Time capacitado\n✓ Docs entregues"),
    ]

    for i, (ac, num, dur, nome, ativs, entrs) in enumerate(fases):
        x = 0.55 + i * 3.20
        box(slide, x, 1.12, 2.95, 5.90, BG_CARD)
        box(slide, x, 1.12, 2.95, 0.06, ac)
        tc = BG_MAIN if ac in (MINT, VANILLA) else WHITE
        box(slide, x+0.15, 1.22, 0.55, 0.55, ac)
        txt(slide, num, x+0.15, 1.22, 0.55, 0.55, sz=12, bold=True, color=tc, align=PP_ALIGN.CENTER)
        txt(slide, dur, x+0.82, 1.28, 2.00, 0.30, sz=8.5, color=ac if ac != VANILLA else BG_MAIN)
        txt(slide, nome, x+0.15, 1.88, 2.65, 0.70, sz=13, bold=True, color=WHITE)
        divider(slide, x+0.15, 2.65, 2.65, ac)
        txt(slide, ativs, x+0.15, 2.75, 2.65, 2.20, sz=8.5, color=WHITE)
        divider(slide, x+0.15, 5.05, 2.65, GRAY_DIM)
        txt(slide, entrs, x+0.15, 5.15, 2.65, 0.80, sz=8.5, color=MINT)

    box(slide, 0.55, 7.10, 12.20, 0.30, ORANGE)
    txt(slide, "Duração total: 4 a 7 semanas  ·  Time Foursys dedicado em período integral",
        0.55, 7.12, 12.20, 0.26, sz=10, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════
# SLIDE 10 — P1: INVESTIMENTO
# ═══════════════════════════════════════════════════════════
def s10_p1_investimento(prs):
    slide = blank(prs)
    header(slide, 10, "P1  ·  Resumo de Investimento",
           "Cenário otimista e conservador — valores Ballpark ±15%",
           tag_text="PROPOSTA 1", tag_color=MINT)

    cenarios = [
        (MINT,   "Otimista",     "160h", "4–5 semanas", "~R$ 39.000"),
        (VANILLA,"Conservador",  "280h", "6–7 semanas", "~R$ 58.000"),
    ]
    for i, (ac, label, horas, prazo, valor) in enumerate(cenarios):
        x = 0.55 + i * 6.55
        box(slide, x, 1.12, 6.10, 2.20, BG_CARD)
        box(slide, x, 1.12, 6.10, 0.06, ac)
        tc = BG_MAIN
        txt(slide, label, x+0.20, 1.22, 5.75, 0.32, sz=13, bold=True, color=ac if ac != VANILLA else BG_MAIN)
        box(slide, x+0.20, 1.62, 5.75, 0.32, BG_MID)
        txt(slide, f"{horas}  ·  {prazo}  ·  {valor}",
            x+0.20, 1.64, 5.75, 0.28, sz=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txt(slide, valor, x+2.30, 1.98, 1.55, 0.60, sz=22, bold=True, color=ORANGE, align=PP_ALIGN.CENTER)

    # Time
    txt(slide, "Composição do Time", 0.75, 3.50, 8.0, 0.30, sz=11, bold=True, color=MINT)
    time_rows = [
        ["Perfil",                      "Otimista",  "Conservador"],
        ["Arquiteto / Tech Lead",         "60h",       "80h"],
        ["DevOps / Platform Engineer",    "60h",       "100h"],
        ["QA Automation Engineer",        "40h",       "100h"],
    ]
    ys = [3.88, 4.32, 4.72, 5.12]
    col_ws = [6.80, 2.55, 2.55]
    col_xs = [0.55, 7.52, 10.15]
    for ri, row in enumerate(time_rows):
        y = ys[ri]
        bg = BG_MID if ri == 0 else (BG_HEADER if ri % 2 == 0 else BG_CARD)
        box(slide, 0.55, y, 12.20, 0.38, bg)
        for ci, (cell, cx, cw) in enumerate(zip(row, col_xs, col_ws)):
            color = ORANGE if ri == 0 else (VANILLA if ci == 0 else WHITE)
            txt(slide, cell, cx+0.08, y+0.05, cw-0.12, 0.28,
                sz=9, bold=(ri == 0), color=color)

    box(slide, 0.55, 5.58, 12.20, 1.10, BG_HEADER)
    notas = [
        "Valores Ballpark — variação de ±15% conforme ajuste de escopo e perfis.",
        "Esforço exato confirmado após kickoff e discovery técnico.",
        "Sustentação e evolução pós-handover: nova proposta sob demanda.",
        "Faturamento sugerido: 30% no kickoff · 40% na entrega da F2 · 30% no aceite final.",
    ]
    for i, n in enumerate(notas):
        txt(slide, f"•  {n}", 0.75, 5.65+i*0.26, 12.00, 0.24, sz=8, color=GRAY_DIM)

# ═══════════════════════════════════════════════════════════
# DIVIDER — PROPOSTA 2
# ═══════════════════════════════════════════════════════════
def s11_divider_p2(prs):
    slide = blank(prs)
    box(slide, 0, 0, 13.33, 7.50, BG_HEADER)
    box(slide, 0, 0, 0.18, 7.50, ORANGE)
    box(slide, 0, 7.43, 13.33, 0.07, ORANGE)
    logo(slide)
    box(slide, 0.55, 1.18, 3.00, 0.32, ORANGE)
    txt(slide, "Proposta 2 de 2", 0.55, 1.18, 3.00, 0.32,
        sz=9, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    txt(slide, "POC de Testes\nde Carga\n+ Capacity Planning",
        0.55, 1.72, 10.00, 3.20, sz=44, bold=True, color=WHITE)
    txt(slide, "Estrutura mínima k6 — Zurich conduz os testes com autonomia.",
        0.55, 5.10, 10.00, 0.45, sz=14, color=MINT)
    txt(slide, "Slides 12 – 15", 0.55, 5.65, 3.00, 0.30, sz=10, color=GRAY_DIM)
    txt(slide, "11 / " + str(TOTAL), 11.83, 0.22, 1.30, 0.30,
        sz=9, color=GRAY_DIM, align=PP_ALIGN.RIGHT)
    wm(slide)

# ═══════════════════════════════════════════════════════════
# SLIDE 12 — P2: ARQUITETURA
# ═══════════════════════════════════════════════════════════
def s12_p2_arquitetura(prs):
    slide = blank(prs)
    header(slide, 12, "P2  ·  Arquitetura — POC de Carga",
           "k6 + Azure Monitor nas VMs existentes — zero nova infraestrutura",
           tag_text="PROPOSTA 2", tag_color=ORANGE)

    camadas = [
        (ORANGE,  "k6 — EXECUTOR DE CARGA (VM existente)",
                  "Script parametrizado · Rampa de carga configurável · 1 fluxo piloto (TIA)"),
        (MINT,    "APLICAÇÃO ALVO — Motor TIA (piloto)",
                  "Fluxo crítico mapeado no kickoff · APIs autenticadas com correlação de tokens"),
        (VANILLA, "AZURE MONITOR + GRAFANA DASHBOARD",
                  "CPU · Memória · Latência · Throughput · Insumos reais para o Business Case"),
    ]
    for i, (ac, title, desc) in enumerate(camadas):
        y = 1.20 + i * 1.65
        box(slide, 0.55, y, 12.20, 1.48, BG_CARD)
        box(slide, 0.55, y, 12.20, 0.05, ac)
        tc = BG_MAIN if ac in (MINT, VANILLA) else WHITE
        box(slide, 0.75, y+0.10, 4.00, 0.38, ac)
        txt(slide, title, 0.75, y+0.10, 4.00, 0.38, sz=9, bold=True, color=tc, align=PP_ALIGN.CENTER)
        txt(slide, desc, 4.90, y+0.20, 7.65, 0.88, sz=10, color=WHITE)
        if i < 2:
            txt(slide, "▼", 6.40, y+1.38, 0.80, 0.26, sz=11, color=ORANGE, align=PP_ALIGN.CENTER)

    # Por que k6
    box(slide, 0.55, 6.30, 12.20, 1.12, BG_MID)
    txt(slide, "Por que k6?", 0.75, 6.38, 2.00, 0.28, sz=10, bold=True, color=ORANGE)
    motivos = ["Open source — zero licença",
               "JavaScript — curva baixa",
               "Integração nativa Azure DevOps",
               "Compatível com Azure Monitor"]
    for i, m in enumerate(motivos):
        x = 2.85 + i * 2.60
        txt(slide, f"✓  {m}", x, 6.38, 2.50, 0.90, sz=9, color=WHITE)

# ═══════════════════════════════════════════════════════════
# SLIDE 13 — P2: ENTREGAS
# ═══════════════════════════════════════════════════════════
def s13_p2_entregas(prs):
    slide = blank(prs)
    header(slide, 13, "P2  ·  O que a Foursys Entrega",
           "Setup do ambiente e capacitação — a Zurich executa os testes",
           tag_text="PROPOSTA 2", tag_color=ORANGE)

    entregas = [
        (ORANGE, "Escolha e setup do k6",
                 "Instalação e configuração na VM Zurich — validado antes da primeira execução"),
        (ORANGE, "1 script base parametrizado",
                 "Fluxo crítico do TIA com rampa de carga configurável e correlação de tokens"),
        (ORANGE, "Modelo de estrutura mínima",
                 "Template replicável para qualquer squad usar nos seus próprios testes futuros"),
        (MINT,   "Configuração do monitoramento",
                 "Azure Monitor conectado ao k6 + dashboard Grafana com as métricas da POC"),
        (MINT,   "Critérios de escala documentados",
                 "Como medir crescimento de carga, interpretar resultados e decidir capacity"),
        (VANILLA,"Workshop de capacitação",
                 "Time Zurich aprende a executar, ajustar carga e interpretar métricas"),
        (VANILLA,"Documentação técnica",
                 "Guia de execução, interpretação e expansão para Sinistros e demais sistemas"),
    ]
    for i, (ac, title, desc) in enumerate(entregas):
        col = i % 2; row = i // 2
        x = 0.55 + col * 6.44
        y = 1.18 + row * 1.52
        box(slide, x, y, 6.20, 1.35, BG_CARD)
        box(slide, x, y, 0.07, 1.35, ac)
        nbadge(slide, f"0{i+1}", x+0.17, y+0.12, sz=0.42, bg=ac)
        txt(slide, title, x+0.75, y+0.12, 5.30, 0.30, sz=11, bold=True, color=WHITE)
        txt(slide, desc,  x+0.17, y+0.62, 5.88, 0.60, sz=9.5, color=MINT)

# ═══════════════════════════════════════════════════════════
# SLIDE 14 — P2: FASES
# ═══════════════════════════════════════════════════════════
def s14_p2_fases(prs):
    slide = blank(prs)
    header(slide, 14, "P2  ·  Fases e Cronograma",
           "Setup e capacitação em 3 fases — 2 a 4 semanas no total",
           tag_text="PROPOSTA 2", tag_color=ORANGE)

    fases = [
        (ORANGE, "F1", "1 sem.", "Discovery\ne Planejamento",
         "Kickoff · Levantamento de APIs e fluxos · Definição de carga · Escolha k6 vs JMeter · Critérios de aceite",
         "✓ Plano aprovado\n✓ Ferramenta definida"),
        (ORANGE, "F2", "1–2 sem.", "Setup e\nScript Piloto",
         "Setup k6 na VM · Script parametrizado TIA · Correlação de tokens · Monitoramento Azure · Execução piloto",
         "✓ Ambiente pronto\n✓ Script validado"),
        (MINT,   "F3", "1 sem.", "Capacitação\ne Handover",
         "Workshop prático com time Zurich · Template replicável entregue · Documentação de operação e expansão",
         "✓ Time capacitado\n✓ Modelo replicável"),
    ]

    xs = [0.55, 4.88, 9.20]
    for i, (ac, num, dur, nome, ativs, entrs) in enumerate(fases):
        x = xs[i]
        w = 4.00
        box(slide, x, 1.12, w, 5.90, BG_CARD)
        box(slide, x, 1.12, w, 0.06, ac)
        tc = BG_MAIN if ac == MINT else WHITE
        box(slide, x+0.18, 1.22, 0.55, 0.55, ac)
        txt(slide, num, x+0.18, 1.22, 0.55, 0.55, sz=12, bold=True, color=tc, align=PP_ALIGN.CENTER)
        txt(slide, dur, x+0.85, 1.28, 3.00, 0.30, sz=8.5, color=ac if ac != MINT else MINT)
        txt(slide, nome, x+0.18, 1.88, 3.65, 0.70, sz=14, bold=True, color=WHITE)
        divider(slide, x+0.18, 2.65, 3.65, ac)
        txt(slide, ativs, x+0.18, 2.75, 3.65, 2.40, sz=9, color=WHITE)
        divider(slide, x+0.18, 5.25, 3.65, GRAY_DIM)
        txt(slide, entrs, x+0.18, 5.35, 3.65, 0.60, sz=9, color=MINT)

    box(slide, 0.55, 7.10, 12.20, 0.30, ORANGE)
    txt(slide, "Duração total: 2 a 4 semanas  ·  Zurich executa os testes de forma autônoma após o handover",
        0.55, 7.12, 12.20, 0.26, sz=10, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════
# SLIDE 15 — P2: INVESTIMENTO
# ═══════════════════════════════════════════════════════════
def s15_p2_investimento(prs):
    slide = blank(prs)
    header(slide, 15, "P2  ·  Resumo de Investimento",
           "Cenário otimista e conservador — valores Ballpark ±15%",
           tag_text="PROPOSTA 2", tag_color=ORANGE)

    cenarios = [
        (ORANGE, "Otimista",    "80h", "2–3 semanas", "~R$ 22.000"),
        (VANILLA,"Conservador", "150h","3–4 semanas", "~R$ 38.000"),
    ]
    for i, (ac, label, horas, prazo, valor) in enumerate(cenarios):
        x = 0.55 + i * 6.55
        box(slide, x, 1.12, 6.10, 2.20, BG_CARD)
        box(slide, x, 1.12, 6.10, 0.06, ac)
        tc = BG_MAIN if ac == VANILLA else WHITE
        txt(slide, label, x+0.20, 1.22, 5.75, 0.32, sz=13, bold=True,
            color=ac if ac != VANILLA else BG_MAIN)
        box(slide, x+0.20, 1.62, 5.75, 0.32, BG_MID)
        txt(slide, f"{horas}  ·  {prazo}  ·  {valor}",
            x+0.20, 1.64, 5.75, 0.28, sz=11, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        txt(slide, valor, x+2.30, 1.98, 1.55, 0.60, sz=22, bold=True, color=ORANGE, align=PP_ALIGN.CENTER)

    txt(slide, "Composição do Time", 0.75, 3.50, 8.0, 0.30, sz=11, bold=True, color=MINT)
    time_rows = [
        ["Perfil",                              "Otimista",  "Conservador"],
        ["Eng. Performance / QA Auto Leader",    "40h",       "80h"],
        ["Eng. Performance / QA Auto Pleno",     "40h",       "70h"],
    ]
    ys = [3.88, 4.32, 4.72]
    col_xs = [0.55, 8.55, 11.15]
    col_ws = [8.10, 2.50, 2.10]
    for ri, row in enumerate(time_rows):
        y = ys[ri]
        bg = BG_MID if ri == 0 else (BG_HEADER if ri % 2 == 0 else BG_CARD)
        box(slide, 0.55, y, 12.20, 0.38, bg)
        for ci, (cell, cx, cw) in enumerate(zip(row, col_xs, col_ws)):
            color = ORANGE if ri == 0 else (VANILLA if ci == 0 else WHITE)
            txt(slide, cell, cx+0.08, y+0.05, cw-0.12, 0.28,
                sz=9, bold=(ri == 0), color=color)

    box(slide, 0.55, 5.28, 12.20, 1.40, BG_HEADER)
    notas = [
        "Valores Ballpark — variação de ±15% conforme escopo e perfis definidos no kickoff.",
        "Esforço exato confirmado após Discovery (F1).",
        "Expansão para Sinistros e demais sistemas: próximo engajamento, nova proposta.",
        "Faturamento sugerido: 40% no kickoff · 60% no aceite do script piloto.",
    ]
    for i, n in enumerate(notas):
        txt(slide, f"•  {n}", 0.75, 5.38+i*0.28, 12.00, 0.26, sz=8, color=GRAY_DIM)

# ═══════════════════════════════════════════════════════════
# SLIDE 16 — VISÃO INTEGRADA (ROADMAP)
# ═══════════════════════════════════════════════════════════
def s16_roadmap(prs):
    slide = blank(prs)
    header(slide, 16, "Visão Integrada — Roadmap",
           "As duas propostas se complementam e podem rodar em paralelo")

    col_defs = [
        (MINT,   "P1 — Grid\n(Sem 1–5)",
                 ["Setup Hub + Nodes", "Pipeline YAML", "SonarQube Gate", "Template de script"]),
        (ORANGE, "P2 — Carga\n(Sem 1–3)",
                 ["Setup k6", "Script piloto TIA", "Dashboard Grafana", "Capacitação"]),
        (VANILLA,"Pós-Entrega\n(Zurich opera)",
                 ["Squads replicam o modelo", "Testes de carga autônomos", "Quality Gate ativo", "Business Case sustentado"]),
        (GRAY_DIM,"Evolução Futura\n(nova proposta)",
                 ["Migração para AKS/K8s", "IA + geração Gherkin", "Dicionário de Massa", "Execução full load testing"]),
    ]
    for i, (ac, title, items) in enumerate(col_defs):
        x = 0.55 + i * 3.20
        box(slide, x, 1.12, 2.90, 5.90, BG_CARD)
        box(slide, x, 1.12, 2.90, 0.06, ac)
        tc = BG_MAIN if ac in (MINT, VANILLA) else WHITE
        txt(slide, title, x+0.15, 1.22, 2.60, 0.65, sz=12, bold=True,
            color=ac if ac not in (VANILLA, GRAY_DIM) else (BG_MAIN if ac == VANILLA else GRAY_DIM))
        divider(slide, x+0.15, 1.94, 2.60, ac if ac != GRAY_DIM else GRAY_DIM)
        for j, item in enumerate(items):
            y = 2.05 + j * 0.75
            box(slide, x+0.15, y, 0.10, 0.10,
                ac if ac != GRAY_DIM else GRAY_DIM)
            txt(slide, item, x+0.35, y-0.06, 2.45, 0.65, sz=9.5, color=WHITE)

    box(slide, 0.55, 7.10, 12.20, 0.30, MINT)
    txt(slide, "Proposta 1 e Proposta 2 podem iniciar em paralelo  ·  Times diferentes  ·  Investimentos independentes",
        0.55, 7.12, 12.20, 0.26, sz=10, bold=True, color=BG_MAIN, align=PP_ALIGN.CENTER)

# ═══════════════════════════════════════════════════════════
# SLIDE 17 — PRÓXIMOS PASSOS
# ═══════════════════════════════════════════════════════════
def s17_proximos(prs):
    slide = blank(prs)
    header(slide, 17, "Próximos Passos",
           "Encaminhamentos para a reunião de 06/04/2026")

    passos = [
        ("01", MINT,   "Confirmar a abordagem P1 e/ou P2",
                       "Paralelo ou sequencial? P1 primeiro?\n▸ Zurich: Adrian Kalczuk / Henrique Santos  ·  06/04"),
        ("02", MINT,   "Validar ambiente disponível para o piloto",
                       "VM de homologação estável para Grid (P1) e execução de carga (P2)?\n▸ Zurich: Adrian Kalczuk  ·  06/04"),
        ("03", ORANGE, "Nomear o QA Platform Owner interno",
                       "Quem será o responsável técnico Zurich pelo Grid após o handover?\n▸ Henrique Santos / time interno  ·  a definir"),
        ("04", ORANGE, "Confirmar prioridade de sistema piloto",
                       "Iniciamos pelo TIA (menor complexidade) — Sinistros na sequência. Concorda?\n▸ Zurich: Henrique / Natalia  ·  06/04"),
        ("05", VANILLA,"Confirmar status do SonarQube",
                       "Previsão para estar ativo? Quem é o responsável interno?\n▸ Time técnico Zurich  ·  a definir"),
        ("06", VANILLA,"Envio da proposta formal com SoW",
                       "Após alinhamento de segunda, envio do Statement of Work detalhado\n▸ Foursys: Letícia / Rodrigo  ·  até 08/04"),
    ]

    xs = [0.55, 7.10]
    ys = [1.15, 2.50, 3.85]
    for i, (num, ac, title, desc) in enumerate(passos):
        col = i % 2; row = i // 2
        x = xs[col]; y = ys[row]
        box(slide, x, y, 5.88, 1.20, BG_CARD)
        box(slide, x, y, 0.07, 1.20, ac)
        nbadge(slide, num, x+0.15, y+0.14, sz=0.42, bg=ac)
        tc = BG_MAIN if ac in (MINT, VANILLA) else WHITE
        txt(slide, title, x+0.73, y+0.10, 5.00, 0.30, sz=11, bold=True, color=WHITE)
        txt(slide, desc,  x+0.20, y+0.52, 5.58, 0.58, sz=8.5, color=MINT)

# ═══════════════════════════════════════════════════════════
# SLIDE 18 — ENCERRAMENTO
# ═══════════════════════════════════════════════════════════
def s18_encerramento(prs):
    slide = blank(prs)
    box(slide, 0, 0, 13.33, 7.50, BG_HEADER)
    box(slide, 0, 0, 0.18, 7.50, ORANGE)
    box(slide, 0, 7.43, 13.33, 0.07, ORANGE)
    box(slide, 8.70, 0, 4.63, 7.50, BG_CARD)
    box(slide, 10.40, 0, 2.93, 7.50, BG_MAIN)
    logo(slide)
    txt(slide, "Prontos para\napoiar a jornada.",
        0.55, 1.50, 8.00, 2.00, sz=46, bold=True, color=WHITE)
    box(slide, 0.55, 3.65, 2.00, 0.06, ORANGE)
    txt(slide, "Foursys configura, integra e capacita. A Zurich opera com autonomia.",
        0.55, 3.82, 8.00, 0.45, sz=14, color=MINT)

    box(slide, 0.55, 4.62, 7.60, 0.82, BG_CARD)
    box(slide, 0.55, 4.62, 7.60, 0.06, MINT)
    txt(slide, "P1 — Selenium Grid + Quality Gateway",
        0.75, 4.70, 7.20, 0.28, sz=10, bold=True, color=MINT)
    txt(slide, "4–7 semanas  ·  160–280h  ·  ~R$ 39k – R$ 58k",
        0.75, 5.00, 7.20, 0.28, sz=9, color=WHITE)

    box(slide, 0.55, 5.52, 7.60, 0.82, BG_CARD)
    box(slide, 0.55, 5.52, 7.60, 0.06, ORANGE)
    txt(slide, "P2 — POC Testes de Carga + Capacity Planning",
        0.75, 5.60, 7.20, 0.28, sz=10, bold=True, color=ORANGE)
    txt(slide, "2–4 semanas  ·  80–150h  ·  ~R$ 22k – R$ 38k",
        0.75, 5.90, 7.20, 0.28, sz=9, color=WHITE)

    txt(slide, "Foursys — Studio QA  |  Proposta Zurich  |  06/04/2026",
        0.55, 6.50, 6.50, 0.28, sz=9, color=GRAY_DIM)
    wm(slide)

# ═══════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════
def main():
    prs = new_prs()
    s01_capa(prs)
    s02_agenda(prs)
    s03_contexto(prs)
    s04_abordagem(prs)
    s05_visao_geral(prs)
    s06_divider_p1(prs)
    s07_p1_arquitetura(prs)
    s08_p1_entregas(prs)
    s09_p1_fases(prs)
    s10_p1_investimento(prs)
    s11_divider_p2(prs)
    s12_p2_arquitetura(prs)
    s13_p2_entregas(prs)
    s14_p2_fases(prs)
    s15_p2_investimento(prs)
    s16_roadmap(prs)
    s17_proximos(prs)
    s18_encerramento(prs)
    prs.save(OUT)
    print(f"Gerado: {OUT}")
    print(f"Slides: {len(list(prs.slides))}")

if __name__ == "__main__":
    main()
