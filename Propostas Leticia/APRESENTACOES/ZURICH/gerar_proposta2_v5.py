# -*- coding: utf-8 -*-
"""
PPT — Proposta 2 v5 — Setup k6 + POC Testes de Carga
Foursys Studio QA | Zurich Insurance | 06/04/2026
Versão aprovada internamente — 3 semanas · Fase 1 + Fase 2
"""
import sys, os, glob, io
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

BG_MAIN   = RGBColor(0x22,0x22,0x39)
BG_HEADER = RGBColor(0x1A,0x1A,0x2E)
BG_CARD   = RGBColor(0x2E,0x2E,0x50)
BG_MID    = RGBColor(0x38,0x38,0x5E)
ORANGE    = RGBColor(0xFF,0x53,0x15)
MINT      = RGBColor(0x89,0xBA,0xB1)
VANILLA   = RGBColor(0xFF,0xE2,0xA9)
WHITE     = RGBColor(0xFF,0xFF,0xFF)
GRAY_DIM  = RGBColor(0x66,0x66,0x77)
GRAY_WM   = RGBColor(0x88,0x88,0x88)
RED_SOFT  = RGBColor(0xE0,0x50,0x50)
GREEN_S   = RGBColor(0x4C,0xB8,0x7A)

FONT  = "Calibri"
TOTAL = 10
BASE  = os.path.join(os.path.expanduser('~'), 'Desktop', 'Propostas Leticia')
OUT   = os.path.join(BASE, 'APRESENTACOES', 'ZURICH',
                     'P2_k6_CargaPerformance_Zurich_v3_cliente_20260406.pptx')

ARCHI_K6   = r"C:\Users\LetíciaAparecidaGonç\.cursor\projects\c-Users-Let-ciaAparecidaGon-Desktop-Propostas-Leticia\assets\zurich_p2_arquitetura_k6.png"
FLUXO_IMG  = r"C:\Users\LetíciaAparecidaGonç\.cursor\projects\c-Users-Let-ciaAparecidaGon-Desktop-Propostas-Leticia\assets\zurich_p2_fluxo_3semanas.png"

INV_OTIMISTA    = "R$ 24.600"
INV_CONSERVADOR = "R$ 33.800"

def get_logo():
    for ref in glob.glob(os.path.join(BASE,'**','*.pptx'), recursive=True):
        try:
            p = Presentation(ref)
            for sl in list(p.slides)[:3]:
                for sh in sl.shapes:
                    if sh.shape_type == 13:
                        return sh.image.blob, sh.image.ext
        except: pass
    return None, None

LOGO_BLOB, _ = get_logo()

def new_prs():
    p = Presentation()
    p.slide_width  = Inches(13.33)
    p.slide_height = Inches(7.50)
    return p

def blank(prs): return prs.slides.add_slide(prs.slide_layouts[6])

def box(slide,l,t,w,h,fill):
    s=slide.shapes.add_shape(1,Inches(l),Inches(t),Inches(w),Inches(h))
    s.fill.solid(); s.fill.fore_color.rgb=fill
    s.line.fill.background(); return s

def txt(slide,text,l,t,w,h,sz=10,bold=False,color=WHITE,
        align=PP_ALIGN.LEFT,italic=False):
    tb=slide.shapes.add_textbox(Inches(l),Inches(t),Inches(w),Inches(h))
    tf=tb.text_frame; tf.word_wrap=True
    for i,line in enumerate(str(text).split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
        p.alignment=align; r=p.add_run(); r.text=line
        r.font.name=FONT; r.font.size=Pt(sz)
        r.font.bold=bold; r.font.italic=italic
        r.font.color.rgb=color
    return tb

def logo(slide):
    if LOGO_BLOB:
        slide.shapes.add_picture(io.BytesIO(LOGO_BLOB),
            Inches(0.55),Inches(0.20),Inches(1.55),Inches(0.45))
    else:
        txt(slide,"FOURSYS",0.55,0.20,1.55,0.40,sz=14,bold=True,color=ORANGE)

def wm(slide):
    txt(slide,"powered by solution center",9.73,7.12,3.40,0.30,
        sz=8,color=GRAY_WM,italic=True,align=PP_ALIGN.RIGHT)

def header(slide,num,title,subtitle,tag=None,tag_bg=ORANGE):
    box(slide,0,0,13.33,7.50,BG_MAIN)
    box(slide,0,0,13.33,1.00,BG_HEADER)
    box(slide,0,1.00,13.33,0.04,ORANGE)
    logo(slide)
    txt(slide,title,2.4,0.12,8.2,0.50,sz=20,bold=True,color=WHITE)
    txt(slide,subtitle,2.4,0.62,8.2,0.30,sz=10,color=MINT)
    txt(slide,f"{num:02d} / {TOTAL}",11.83,0.22,1.30,0.30,
        sz=9,color=GRAY_DIM,align=PP_ALIGN.RIGHT)
    if tag:
        box(slide,10.10,0.68,1.65,0.26,tag_bg)
        tc=BG_MAIN if tag_bg in(MINT,VANILLA) else WHITE
        txt(slide,tag,10.10,0.69,1.65,0.24,sz=8,bold=True,color=tc,align=PP_ALIGN.CENTER)
    wm(slide)

def lpanel(slide,l,t,w,h,accent=MINT,dark=False):
    box(slide,l,t,w,h,BG_HEADER if dark else BG_CARD)
    box(slide,l,t,0.07,h,accent)

def nbadge(slide,n,l,t,sz=0.44,bg=ORANGE):
    box(slide,l,t,sz,sz,bg)
    tc=BG_MAIN if bg in(VANILLA,MINT) else WHITE
    txt(slide,str(n),l,t,sz,sz,sz=12,bold=True,color=tc,align=PP_ALIGN.CENTER)

def icon_card(slide,icon,label,sublabel,l,t,w,h,accent=MINT):
    box(slide,l,t,w,h,BG_CARD)
    box(slide,l,t,w,0.05,accent)
    txt(slide,icon,l,t+0.10,w,0.55,sz=26,align=PP_ALIGN.CENTER,color=accent)
    txt(slide,label,l,t+0.70,w,0.35,sz=11,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
    if sublabel:
        txt(slide,sublabel,l+0.10,t+1.08,w-0.20,0.55,sz=8.5,color=MINT,align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════
# SLIDE 1 — CAPA
# ══════════════════════════════════════════════
def s1_capa(prs):
    slide=blank(prs)
    box(slide,0,0,13.33,7.50,BG_HEADER)
    box(slide,0,0,0.18,7.50,ORANGE)
    box(slide,0,7.43,13.33,0.07,ORANGE)
    box(slide,8.80,0,4.53,7.50,BG_CARD)
    box(slide,10.50,0,2.83,7.50,BG_MAIN)
    logo(slide)
    box(slide,0.55,1.15,3.80,0.30,ORANGE)
    txt(slide,"Studio QA  ·  Proposta 2  ·  Testes de Carga e Performance  ·  Zurich",
        0.55,1.15,4.80,0.30,sz=9,bold=True,color=WHITE)
    txt(slide,"POC k6\nTestes de Carga e Performance",
        0.55,1.65,8.20,2.00,sz=40,bold=True,color=WHITE)
    box(slide,0.55,3.75,1.80,0.06,ORANGE)
    txt(slide,"Consultoria · Setup Inicial · Scripts Piloto · Baseline de Performance",
        0.55,3.92,8.00,0.40,sz=13,color=MINT)
    box(slide,0.55,4.65,7.80,2.20,BG_CARD)
    box(slide,0.55,4.65,7.80,0.06,MINT)
    items=[
        ("⚡","Ferramenta",  "k6 (Grafana Labs)"),
        ("🎯","Sistemas",    "Motor TIA + Sinistros"),
        ("📅","Duração",     "3 semanas — Fase 1"),
        ("📈","Objetivo",    "Baseline + Business Case"),
    ]
    for i,(ic,lb,val) in enumerate(items):
        x=0.75+i*1.90
        txt(slide,ic,  x,4.80,1.70,0.40,sz=18,align=PP_ALIGN.CENTER,color=MINT)
        txt(slide,lb,  x,5.22,1.70,0.26,sz=8, bold=True,color=MINT,align=PP_ALIGN.CENTER)
        txt(slide,val, x,5.50,1.70,0.26,sz=9, color=WHITE,align=PP_ALIGN.CENTER)
    box(slide,0.55,6.05,7.80,0.55,BG_MID)
    txt(slide,"Proposta Comercial v1.0  ·  Estimativa ±15%  ·  Válida por 15 dias corridos",
        0.75,6.12,7.50,0.35,sz=9,bold=True,color=VANILLA)
    txt(slide,"Foursys Studio QA  ·  k6 · Carga e Performance  ·  06/04/2026",0.55,6.70,6.00,0.25,sz=8,color=GRAY_DIM)
    wm(slide)

# ══════════════════════════════════════════════
# SLIDE 2 — POSICIONAMENTO
# ══════════════════════════════════════════════
def s2_posicionamento(prs):
    slide=blank(prs)
    header(slide,2,"Posicionamento","O papel da Foursys neste engajamento")
    box(slide,0.55,1.12,12.20,1.22,BG_CARD)
    box(slide,0.55,1.12,12.20,0.06,ORANGE)
    txt(slide,"\"A Foursys não espera o ambiente estar pronto para começar.",
        0.75,1.22,11.80,0.40,sz=16,bold=True,color=WHITE)
    txt(slide,"A Foursys chega, avalia, orienta e estrutura — é exatamente para isso que está sendo contratada.\"",
        0.75,1.64,11.80,0.44,sz=11,color=MINT,italic=True)
    cards=[
        ("🔍","Avalia","VM, ambiente\ne ferramenta",MINT),
        ("🗺️","Define","Fluxos piloto\nTIA e Sinistros",MINT),
        ("🔧","Instala","k6 + Azure Monitor\n+ Grafana",ORANGE),
        ("📝","Cria","Scripts piloto\ncom métricas reais",ORANGE),
        ("📊","Entrega","Baseline + relatório\npara o Business Case",VANILLA),
    ]
    for i,(ic,title,desc,ac) in enumerate(cards):
        x=0.55+i*2.56
        icon_card(slide,ic,title,desc,x,2.52,2.35,1.95,accent=ac)
        if i<4:
            txt(slide,"→",x+2.22,3.16,0.45,0.38,sz=20,bold=True,
                color=ORANGE,align=PP_ALIGN.CENTER)
    box(slide,0.55,4.68,12.20,0.34,BG_MID)
    box(slide,0.55,4.68,12.20,0.04,GRAY_DIM)
    txt(slide,"Único requisito antes do kickoff:",
        0.75,4.74,4.00,0.22,sz=9,bold=True,color=ORANGE)
    txt(slide,"Acesso à VM + credenciais dos sistemas  ·  O restante é trabalho da Foursys.",
        4.60,4.74,8.00,0.22,sz=9,color=MINT)
    box(slide,0.55,5.14,12.20,1.96,BG_HEADER)
    box(slide,0.55,5.14,12.20,0.04,GRAY_DIM)
    txt(slide,"Após o handover, a Zurich assume:",
        0.75,5.22,11.80,0.26,sz=10,bold=True,color=GRAY_DIM)
    assume=[
        "Execução dos testes com os scripts piloto entregues",
        "Interpretação dos resultados e decisão de go/no-go",
        "Construção do Business Case com os dados gerados",
        "Contratação da Fase 2 para expansão (sob demanda)",
    ]
    for i,a in enumerate(assume):
        x=0.75+i*3.05
        txt(slide,f"•  {a}",x,5.56,2.90,0.65,sz=9,color=WHITE)

# ══════════════════════════════════════════════
# SLIDE 3 — ESCOPO FASE 1 / FASE 2
# ══════════════════════════════════════════════
def s3_escopo(prs):
    slide=blank(prs)
    header(slide,3,"Escopo","Fase 1 — esta proposta · Fase 2 — próxima proposta")
    lpanel(slide,0.55,1.12,5.90,5.90,accent=MINT)
    txt(slide,"✅  Fase 1 — Esta Proposta",0.75,1.22,5.55,0.38,sz=13,bold=True,color=MINT)
    in_items=[
        ("🔍","Consultoria e Planejamento","Confirmação da ferramenta · fluxos piloto · validação de VM"),
        ("⚙️","Setup k6 nas VMs Zurich",   "Instalação, configuração e variáveis de ambiente"),
        ("📊","Azure Monitor + Grafana",    "Dashboard básico: CPU, memória, latência, throughput"),
        ("📝","Script piloto TIA",          "Fluxo mais simples — objetivo: gerar a primeira métrica"),
        ("📝","Script piloto Sinistros",    "Fluxo mais simples — ASP.NET legado"),
        ("📈","Baseline de performance",    "Primeiros números reais de TIA e Sinistros"),
        ("📋","Relatório Business Case",    "Insumos técnicos e financeiros para decisão interna"),
    ]
    for i,(ic,title,desc) in enumerate(in_items):
        y=1.72+i*0.72
        box(slide,0.75,y,5.55,0.65,BG_MID)
        box(slide,0.75,y,0.05,0.65,MINT)
        txt(slide,ic,  0.85,y+0.12,0.42,0.38,sz=14,align=PP_ALIGN.CENTER,color=MINT)
        txt(slide,title,1.35,y+0.06,4.75,0.26,sz=10,bold=True,color=WHITE)
        txt(slide,desc, 1.35,y+0.34,4.75,0.24,sz=8.5,color=MINT)

    lpanel(slide,7.10,1.12,5.70,5.90,accent=VANILLA,dark=True)
    txt(slide,"🔜  Fase 2 — Próxima Proposta",7.30,1.22,5.30,0.38,sz=13,bold=True,color=VANILLA)
    out_items=[
        "Scripts completos (todos os cenários mapeados, possíveis e viáveis)",
        "Correlações avançadas — JWT complexo e sessão ASP.NET profunda",
        "Integração Azure DevOps — pipeline YAML automático",
        "Template replicável para outras squads",
        "Expansão para sistemas além de TIA e Sinistros",
        "Workshop estruturado com o time QA Zurich",
        "Documentação completa e runbook de operação",
    ]
    for i,item in enumerate(out_items):
        y=1.72+i*0.72
        box(slide,7.30,y,5.30,0.65,BG_MID)
        box(slide,7.30,y,0.05,0.65,VANILLA)
        txt(slide,"→",7.42,y+0.17,0.30,0.30,sz=12,bold=True,color=VANILLA,align=PP_ALIGN.CENTER)
        txt(slide,item,7.80,y+0.18,4.60,0.30,sz=9.5,color=WHITE)
    box(slide,7.30,6.88,5.30,0.06,ORANGE)
    txt(slide,"Fase 2: estimativa indicativa R$ 55.000–85.000 · 6 a 8 semanas · detalhe após BC",
        7.30,6.96,5.30,0.24,sz=8,italic=True,color=VANILLA)

# ══════════════════════════════════════════════
# SLIDE 4 — ARQUITETURA DA SOLUÇÃO (ícones)
# ══════════════════════════════════════════════
def s4_arquitetura(prs):
    slide=blank(prs)
    header(slide,4,"Arquitetura da Solução","k6 na VM · Azure Monitor · Grafana Dashboard")

    # Nó 1 — VM Zurich + k6
    box(slide,0.55,1.20,2.55,3.80,BG_CARD)
    box(slide,0.55,1.20,2.55,0.06,MINT)
    txt(slide,"💻",0.55,1.32,2.55,0.70,sz=36,align=PP_ALIGN.CENTER,color=MINT)
    txt(slide,"VM Zurich",0.55,2.08,2.55,0.34,sz=13,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
    box(slide,0.85,2.52,1.95,0.06,GRAY_DIM)
    txt(slide,"⚡",0.55,2.66,2.55,0.55,sz=30,align=PP_ALIGN.CENTER,color=ORANGE)
    txt(slide,"k6 Runner",0.55,3.26,2.55,0.30,sz=12,bold=True,color=ORANGE,align=PP_ALIGN.CENTER)
    txt(slide,"open source · JS · leve",0.55,3.58,2.55,0.24,sz=8.5,color=MINT,align=PP_ALIGN.CENTER)
    box(slide,0.75,4.00,2.15,0.70,BG_MID)
    txt(slide,"Scripts Piloto\nTIA  ·  Sinistros",0.75,4.06,2.15,0.58,sz=9,bold=True,
        color=VANILLA,align=PP_ALIGN.CENTER)

    # Seta 1
    box(slide,3.18,2.82,0.55,0.06,ORANGE)
    box(slide,3.62,2.68,0.18,0.34,ORANGE)
    txt(slide,"disparo",3.18,3.00,0.75,0.22,sz=7.5,color=GRAY_DIM,align=PP_ALIGN.CENTER)

    # Nó 2 — Sistemas alvo (TIA + Sinistros)
    # TIA
    box(slide,3.88,1.20,2.60,1.78,BG_CARD)
    box(slide,3.88,1.20,2.60,0.06,ORANGE)
    txt(slide,"🏢",3.88,1.30,2.60,0.55,sz=28,align=PP_ALIGN.CENTER,color=ORANGE)
    txt(slide,"Motor TIA",3.88,1.90,2.60,0.30,sz=12,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
    txt(slide,"Angular · .NET",3.88,2.22,2.60,0.24,sz=8.5,color=MINT,align=PP_ALIGN.CENTER)
    txt(slide,"cotação · emissão",3.88,2.48,2.60,0.24,sz=8,color=GRAY_DIM,align=PP_ALIGN.CENTER)
    # Sinistros
    box(slide,3.88,3.22,2.60,1.78,BG_CARD)
    box(slide,3.88,3.22,2.60,0.06,MINT)
    txt(slide,"📋",3.88,3.32,2.60,0.55,sz=28,align=PP_ALIGN.CENTER,color=MINT)
    txt(slide,"Sinistros",3.88,3.92,2.60,0.30,sz=12,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
    txt(slide,"ASP.NET Legado",3.88,4.24,2.60,0.24,sz=8.5,color=MINT,align=PP_ALIGN.CENTER)
    txt(slide,"abertura · tramitação",3.88,4.50,2.60,0.24,sz=8,color=GRAY_DIM,align=PP_ALIGN.CENTER)

    # Seta 2
    box(slide,6.56,2.82,0.55,0.06,ORANGE)
    box(slide,7.00,2.68,0.18,0.34,ORANGE)
    txt(slide,"métricas",6.56,3.00,0.75,0.22,sz=7.5,color=GRAY_DIM,align=PP_ALIGN.CENTER)

    # Nó 3 — Azure Monitor
    box(slide,7.26,1.20,2.55,3.80,BG_CARD)
    box(slide,7.26,1.20,2.55,0.06,ORANGE)
    txt(slide,"📊",7.26,1.32,2.55,0.70,sz=36,align=PP_ALIGN.CENTER,color=ORANGE)
    txt(slide,"Azure Monitor",7.26,2.08,2.55,0.34,sz=12,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
    txt(slide,"coleta · alertas",7.26,2.44,2.55,0.24,sz=8.5,color=MINT,align=PP_ALIGN.CENTER)
    box(slide,7.50,2.78,2.08,0.06,GRAY_DIM)
    items_mon=["CPU e memória","Latência (p95, p99)","Throughput (RPS)","Taxa de erro"]
    for i,it in enumerate(items_mon):
        txt(slide,f"• {it}",7.36,2.92+i*0.38,2.35,0.32,sz=9,color=WHITE)

    # Seta 3
    box(slide,9.89,2.82,0.55,0.06,ORANGE)
    box(slide,10.33,2.68,0.18,0.34,ORANGE)
    txt(slide,"dashboard",9.89,3.00,0.75,0.22,sz=7.5,color=GRAY_DIM,align=PP_ALIGN.CENTER)

    # Nó 4 — Grafana
    box(slide,10.59,1.20,2.55,3.80,BG_CARD)
    box(slide,10.59,1.20,2.55,0.06,VANILLA)
    txt(slide,"📈",10.59,1.32,2.55,0.70,sz=36,align=PP_ALIGN.CENTER,color=VANILLA)
    txt(slide,"Grafana",10.59,2.08,2.55,0.34,sz=12,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
    txt(slide,"mesmo fabricante do k6",10.59,2.44,2.55,0.24,sz=8.5,color=MINT,align=PP_ALIGN.CENTER)
    box(slide,10.83,2.78,2.08,0.06,GRAY_DIM)
    items_graf=["Tempo real","Histórico de execuções","Comparativo TIA vs Sinistros","Exportável para BC"]
    for i,it in enumerate(items_graf):
        txt(slide,f"• {it}",10.68,2.92+i*0.38,2.35,0.32,sz=9,color=WHITE)

    # Linha de métricas rodapé
    box(slide,0.55,5.18,12.20,0.04,GRAY_DIM)
    box(slide,0.55,5.28,12.20,0.42,BG_MID)
    txt(slide,"métricas coletadas:   latência (ms)  ·  throughput (req/s)  ·  taxa de erro (%)  ·  CPU (%)  ·  memória (MB)",
        0.55,5.34,12.20,0.30,sz=9.5,color=MINT,align=PP_ALIGN.CENTER)

    # Rodapé componentes
    box(slide,0.55,5.78,12.20,0.04,GRAY_DIM)
    comps=[("⚡","k6","Open source · zero licença"),
           ("💻","VM Zurich","Infra existente · sem custo adicional"),
           ("📊","Azure Monitor","Integração nativa · alertas"),
           ("📈","Grafana","Real-time · mesmo fabricante")]
    for i,(ic,nome,desc) in enumerate(comps):
        x=0.55+i*3.20
        box(slide,x,5.88,3.00,1.42,BG_CARD)
        box(slide,x,5.88,3.00,0.04,MINT if i%2==0 else ORANGE)
        txt(slide,f"{ic}  {nome}",x+0.12,5.96,2.75,0.28,sz=10,bold=True,color=WHITE)
        txt(slide,desc,x+0.12,6.28,2.75,0.24,sz=8.5,color=MINT)

# ══════════════════════════════════════════════
# SLIDE 5 — FLUXO 3 SEMANAS (ícones)
# ══════════════════════════════════════════════
def s5_fluxo(prs):
    slide=blank(prs)
    header(slide,5,"Fluxo por Semana","3 semanas · do kickoff ao baseline de carga e performance")
    semanas=[
        (MINT,   "S1","🔍","Discovery +\nPreparação",
         ["Kickoff com time técnico Zurich",
          "Foursys avalia VM e recomenda ajustes",
          "Foursys define ferramenta: k6 ou JMeter",
          "Foursys mapeia fluxos TIA e Sinistros",
          "Validar conectividade VM → sistemas",
          "Orientação: massa de dados mínima"],
         ["✓ Ferramenta definida c/ justificativa",
          "✓ Ambiente pronto para o setup",
          "✓ Fluxos piloto documentados",
          "✓ Plano das Semanas 2 e 3 aprovado"]),
        (ORANGE, "S2","⚙️","Setup k6 +\nScript TIA",
         ["Instalar k6 e dependências na VM",
          "Variáveis de ambiente e paths",
          "Azure Monitor + Grafana ativo",
          "Script piloto TIA — fluxo de cotação",
          "Execução piloto TIA com Zurich",
          "Primeiras métricas de TIA coletadas"],
         ["✓ k6 instalado e funcionando",
          "✓ Dashboard Grafana básico ativo",
          "✓ Script TIA gerando métricas reais"]),
        (VANILLA,"S3","📊","Script Sinistros +\nBaseline + Entrega",
         ["Script piloto Sinistros — abertura",
          "Execução piloto Sinistros + métricas",
          "Baseline TIA + Sinistros consolidado",
          "Relatório até 3 páginas para o BC",
          "Orientação 30min: como usar os dados",
          "Apresentação + aceite formal"],
         ["✓ Script Sinistros gerando métricas",
          "✓ Baseline performance TIA + Sinistros",
          "✓ Relatório pronto para Business Case",
          "✓ Aceite formal da Zurich"]),
    ]
    for i,(ac,num,ic,nome,ativs,entrs) in enumerate(semanas):
        x=0.55+i*4.28
        w=4.06
        box(slide,x,1.12,w,5.90,BG_CARD)
        box(slide,x,1.12,w,0.06,ac)
        tc=BG_MAIN if ac in(MINT,VANILLA) else WHITE
        box(slide,x+0.15,1.22,0.52,0.52,ac)
        txt(slide,num,x+0.15,1.22,0.52,0.52,sz=11,bold=True,color=tc,align=PP_ALIGN.CENTER)
        txt(slide,ic,x+0.82,1.20,0.65,0.55,sz=24,align=PP_ALIGN.LEFT,color=ac)
        txt(slide,nome,x+0.15,1.84,w-0.25,0.68,sz=13,bold=True,color=WHITE)
        box(slide,x+0.15,2.58,w-0.25,0.04,ac)
        txt(slide,"Atividades",x+0.15,2.66,w-0.25,0.24,sz=8.5,bold=True,
            color=ac if ac!=VANILLA else BG_MAIN)
        for j,a in enumerate(ativs):
            txt(slide,f"• {a}",x+0.18,2.96+j*0.28,w-0.30,0.26,sz=8,color=WHITE)
        # Divisor entregas
        box(slide,x+0.15,4.72,w-0.25,0.04,ac)
        box(slide,x+0.15,4.80,w-0.25,len(entrs)*0.28+0.14,BG_MID)
        txt(slide,"Entregáveis",x+0.20,4.82,w-0.30,0.24,sz=8.5,bold=True,color=MINT)
        for j,e in enumerate(entrs):
            txt(slide,e,x+0.20,5.10+j*0.28,w-0.30,0.26,sz=8,color=MINT)
        if i < 2:
            txt(slide,"→",x+w+0.05,3.00,0.30,0.40,sz=22,bold=True,
                color=ORANGE,align=PP_ALIGN.CENTER)
    box(slide,0.55,7.10,12.20,0.30,ORANGE)
    txt(slide,"Duração total: 3 semanas  ·  Único requisito: acesso  ·  Foursys conduz de ponta a ponta",
        0.55,7.12,12.20,0.26,sz=9.5,bold=True,color=WHITE,align=PP_ALIGN.CENTER)

# ══════════════════════════════════════════════
# SLIDE 6 — PREMISSAS
# ══════════════════════════════════════════════
def s6_premissas(prs):
    slide=blank(prs)
    header(slide,6,"Premissas","Único requisito: acesso · o restante é trabalho da Foursys")
    # Bloco destaque — único requisito
    box(slide,0.55,1.12,12.20,1.58,BG_CARD)
    box(slide,0.55,1.12,12.20,0.06,RED_SOFT)
    txt(slide,"🔴  Único requisito antes do kickoff — acesso",
        0.75,1.22,11.80,0.30,sz=11,bold=True,color=WHITE)
    txt(slide,"A definição de ferramenta, dimensionamento de VM e mapeamento de fluxos são trabalho da Foursys durante o projeto.",
        0.75,1.54,11.80,0.26,sz=9,italic=True,color=MINT)
    req=[
        ("🔑","Acesso à VM com permissão de instalação",
         "Foursys precisa entrar na VM e instalar softwares — sem isso, nada começa.",
         "Adrian Kalczuk"),
        ("🔐","Credenciais dos sistemas TIA e Sinistros",
         "Usuário/senha para os ambientes de homologação — necessário para criar os scripts.",
         "Time técnico Zurich"),
        ("👤","Contato técnico disponível nas 3 semanas",
         "Não é dedicação integral — apenas disponibilidade para validações rápidas.",
         "Henrique Santos"),
    ]
    for i,(ic,title,desc,resp) in enumerate(req):
        x=0.75+i*4.05
        box(slide,x,1.88,3.80,0.72,BG_MID)
        box(slide,x,1.88,3.80,0.04,RED_SOFT)
        txt(slide,f"{ic}  {title}",x+0.10,1.96,3.60,0.26,sz=9,bold=True,color=WHITE)
        txt(slide,f"▸ {resp}",x+0.10,2.24,3.60,0.22,sz=8,color=GRAY_DIM)

    # Bloco riscos de prazo
    box(slide,0.55,2.80,12.20,0.34,BG_MID)
    box(slide,0.55,2.80,0.08,0.34,ORANGE)
    txt(slide,"🟠  Riscos de prazo durante o projeto — sem custo adicional para a Zurich",
        0.72,2.88,11.80,0.22,sz=9.5,bold=True,color=WHITE)
    riscos=[
        ("Ambiente de homologação instável nas Semanas 2 ou 3",
         "Indisponibilidade durante execução dos pilotos exige reagendamento.",
         "Adrian Kalczuk"),
        ("Aceite dos scripts em até 2 dias úteis após cada entrega",
         "TIA ao final da S2 · Sinistros ao final da S3. Atrasos deslocam o prazo proporcionalmente.",
         "Henrique Santos"),
    ]
    for i,(title,desc,resp) in enumerate(riscos):
        y=3.22+i*0.82
        box(slide,0.55,y,12.20,0.72,BG_CARD if i%2==0 else BG_HEADER)
        box(slide,0.55,y,0.05,0.72,ORANGE)
        txt(slide,title,0.72,y+0.08,9.50,0.26,sz=9,bold=True,color=WHITE)
        txt(slide,desc, 0.72,y+0.38,9.50,0.24,sz=8.5,color=MINT)
        txt(slide,resp, 10.30,y+0.22,2.30,0.26,sz=8,color=GRAY_DIM,align=PP_ALIGN.RIGHT)

    box(slide,0.55,4.96,12.20,0.38,BG_MID)
    box(slide,0.55,4.96,12.20,0.04,MINT)
    txt(slide,"A Foursys conduz o projeto de ponta a ponta. Descobre, define, instala e entrega — com apenas acesso garantido.",
        0.72,5.04,11.80,0.24,sz=9,italic=True,color=MINT)

# ══════════════════════════════════════════════
# SLIDE 7 — MACRO CRONOGRAMA
# ══════════════════════════════════════════════
def s7_cronograma(prs):
    slide=blank(prs)
    header(slide,7,"Macro Cronograma","3 semanas · foco único por semana")
    cols=[
        (MINT,   "Semana 1","Discovery +\nValidação de Ambiente",
                 "Kickoff · Ferramenta\nVMs · Fluxos piloto",
                 "VM pronta · Plano ✓","Acesso/ambiente"),
        (ORANGE, "Semana 2","Setup k6\n+ Script Piloto TIA",
                 "k6 na VM · Monitor\nGrafana · Script TIA",
                 "k6 no ar · TIA ✓","Conectividade VM"),
        (VANILLA,"Semana 3","Script Sinistros\n+ Baseline + Entrega",
                 "Script Sinistros\nBaseline · Relatório",
                 "Baseline · BC ✓","Sessão legada"),
    ]
    row_labels=["Semana","Foco","Atividades","Entrega","Risco"]
    row_ys=[1.12,1.68,2.38,3.75,4.55]
    row_hs=[0.50,0.64,1.30,0.70,0.70]
    col_w=3.85
    for ri,(label,y,h) in enumerate(zip(row_labels,row_ys,row_hs)):
        box(slide,0.10,y,1.28,h,BG_HEADER)
        box(slide,0.10,y,0.05,h,GRAY_DIM)
        txt(slide,label,0.20,y+h/2-0.15,1.10,0.30,sz=9,bold=True,color=GRAY_DIM)
    for ci,(ac,sem,foco,ativs,entrega,risco) in enumerate(cols):
        x=1.45+ci*3.84
        tc=BG_MAIN if ac in(MINT,VANILLA) else WHITE
        box(slide,x,1.12,col_w,0.50,ac)
        txt(slide,sem,x,1.14,col_w,0.44,sz=13,bold=True,color=tc,align=PP_ALIGN.CENTER)
        box(slide,x,1.68,col_w,0.64,BG_MID)
        txt(slide,foco,x+0.08,1.72,col_w-0.16,0.56,sz=11,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
        box(slide,x,2.38,col_w,1.30,BG_CARD)
        txt(slide,ativs,x+0.12,2.46,col_w-0.22,1.10,sz=9.5,color=WHITE)
        box(slide,x,3.75,col_w,0.70,BG_MID)
        box(slide,x,3.75,col_w,0.04,ac)
        txt(slide,"✓  "+entrega,x+0.12,3.85,col_w-0.20,0.50,sz=9.5,bold=True,color=MINT)
        risco_bg=ORANGE if "Conectividade" in risco or "Sessão" in risco else BG_HEADER
        box(slide,x,4.55,col_w,0.70,risco_bg)
        box(slide,x,4.55,col_w,0.04,RED_SOFT)
        txt(slide,"⚠  "+risco,x+0.12,4.64,col_w-0.20,0.50,sz=9,
            color=WHITE if risco_bg==ORANGE else GRAY_DIM)
    box(slide,0.10,5.38,13.10,0.04,GRAY_DIM)
    txt(slide,"Duração total: 3 semanas  ·  ~115–160h  ·  Especialista + Pleno + QA Lead",
        0.10,5.48,13.10,0.28,sz=9,color=GRAY_DIM)

# ══════════════════════════════════════════════
# SLIDE 8 — BUSINESS CASE + FASE 2
# ══════════════════════════════════════════════
def s8_bc_fase2(prs):
    slide=blank(prs)
    header(slide,8,"Business Case & Fase 2","O que esta POC gera e o que vem depois")

    # Lado esquerdo — O que a POC entrega para o Business Case
    lpanel(slide,0.55,1.12,5.90,5.90,accent=GREEN_S)
    txt(slide,"📈  O que esta POC entrega",0.75,1.22,5.55,0.35,sz=13,bold=True,color=GREEN_S)
    txt(slide,"Insumos técnicos e financeiros para decisão interna da Zurich:",
        0.75,1.60,5.55,0.26,sz=9,italic=True,color=GRAY_DIM)
    outputs=[
        ("📊","Baseline real de TIA e Sinistros","Latência, throughput, taxa de erro"),
        ("💻","Capacidade atual por VM",          "Quantos usuários simultâneos"),
        ("⚖️","Comportamento sob carga",           "Limite antes de degradar"),
        ("📐","Estimativa de hardware",            "Para escalar aos 60+ sistemas"),
        ("✅","k6 validado no ambiente",            "Ferramenta confirmada e funcionando"),
    ]
    y=2.00
    for ic,title,desc in outputs:
        box(slide,0.75,y,5.55,0.68,BG_MID)
        box(slide,0.75,y,0.04,0.68,GREEN_S)
        txt(slide,ic, 0.87,y+0.14,0.40,0.38,sz=16,color=GREEN_S,align=PP_ALIGN.CENTER)
        txt(slide,title,1.36,y+0.08,4.70,0.26,sz=10,bold=True,color=WHITE)
        txt(slide,desc, 1.36,y+0.36,4.70,0.24,sz=8.5,color=MINT)
        y+=0.76
    box(slide,0.75,5.60,5.55,0.32,BG_CARD)
    box(slide,0.75,5.60,5.55,0.04,ORANGE)
    txt(slide,"Business Case aprovado → Zurich contrata a Fase 2",
        0.88,5.66,5.30,0.22,sz=9,bold=True,color=ORANGE)

    # Lado direito — Fase 2
    lpanel(slide,7.10,1.12,5.70,5.90,accent=VANILLA,dark=True)
    txt(slide,"🔜  Fase 2 — O que vem depois",7.30,1.22,5.30,0.35,sz=13,bold=True,color=VANILLA)
    txt(slide,"Expansão e padronização após aprovação do Business Case:",
        7.30,1.60,5.30,0.26,sz=9,italic=True,color=GRAY_DIM)
    fase2=[
        ("📝","Scripts completos",    "Todos os cenários mapeados, possíveis e viáveis"),
        ("🔗","Integração DevOps",    "Pipeline YAML com disparo automático"),
        ("📄","Template replicável",  "Padrão para qualquer squad criar seu script"),
        ("🏢","60+ sistemas",         "Expansão para toda a plataforma Zurich"),
        ("🎓","Workshop estruturado", "Capacitação completa do time QA"),
        ("📚","Docs + runbook",       "Documentação técnica completa"),
        ("🔄","Sustentação",          "Modelo recorrente — Quality as a Service"),
    ]
    y=2.00
    for ic,title,desc in fase2:
        box(slide,7.30,y,5.30,0.68,BG_MID)
        box(slide,7.30,y,0.04,0.68,VANILLA)
        txt(slide,ic, 7.42,y+0.14,0.40,0.38,sz=16,color=VANILLA,align=PP_ALIGN.CENTER)
        txt(slide,title,7.90,y+0.08,4.58,0.26,sz=10,bold=True,color=WHITE)
        txt(slide,desc, 7.90,y+0.36,4.58,0.24,sz=8.5,color=MINT)
        y+=0.76

# ══════════════════════════════════════════════
# SLIDE 9 — TIME E INVESTIMENTO
# ══════════════════════════════════════════════
def s9_investimento(prs):
    slide=blank(prs)
    header(slide,9,"Time e Investimento","Estimativa ±15% — POC Carga e Performance · Fase 1 · 3 semanas")

    lpanel(slide,0.55,1.12,5.90,5.90,accent=MINT)
    txt(slide,"👥  Composição do Time",0.75,1.22,5.55,0.35,sz=13,bold=True,color=MINT)
    perfis=[
        ("⭐","Especialista QA Performance","QA Auto Leader · Full time","60–80h",MINT),
        ("🔧","Pleno QA Performance","QA Auto Pleno · Full time","40–60h",ORANGE),
        ("📋","QA Lead / Coordenação","QA Leader TMO · Part time","15–20h",VANILLA),
    ]
    for i,(ic,nome,cargo,horas,ac) in enumerate(perfis):
        y=1.72+i*1.68
        box(slide,0.75,y,5.55,1.52,BG_MID)
        box(slide,0.75,y,0.05,1.52,ac)
        txt(slide,ic,  0.90,y+0.40,0.55,0.55,sz=24,color=ac)
        txt(slide,nome, 1.55,y+0.18,4.55,0.30,sz=12,bold=True,color=WHITE)
        txt(slide,cargo,1.55,y+0.52,4.55,0.28,sz=9,color=MINT)
        box(slide,4.55,y+0.85,1.55,0.38,BG_CARD)
        txt(slide,horas,4.55,y+0.90,1.55,0.28,sz=14,bold=True,color=ac,align=PP_ALIGN.CENTER)
    box(slide,0.75,6.70,5.55,0.26,ORANGE)
    txt(slide,"Total:  ~115–160h",0.75,6.72,5.55,0.22,sz=11,bold=True,
        color=WHITE,align=PP_ALIGN.CENTER)

    lpanel(slide,7.10,1.12,5.70,5.90,accent=ORANGE,dark=True)
    txt(slide,"💰  Cenários de Investimento",7.30,1.22,5.30,0.35,sz=13,bold=True,color=ORANGE)
    cenarios=[
        (MINT,   "Otimista",    "~115h","3 semanas",   INV_OTIMISTA,
         "30% = R$ 7.380","30% = R$ 7.380","40% = R$ 9.840"),
        (VANILLA,"Conservador", "~160h","3–4 semanas", INV_CONSERVADOR,
         "30% = R$ 10.140","30% = R$ 10.140","40% = R$ 13.520"),
    ]
    for i,(ac,label,horas,prazo,valor,fat1,fat2,fat3) in enumerate(cenarios):
        y=1.72+i*2.20
        box(slide,7.30,y,5.30,2.04,BG_MID)
        box(slide,7.30,y,5.30,0.05,ac)
        tc_label=BG_MAIN if ac==VANILLA else ac
        txt(slide,label,7.50,y+0.12,2.00,0.32,sz=13,bold=True,color=tc_label)
        box(slide,10.40,y+0.08,2.00,0.55,BG_CARD)
        txt(slide,valor,10.40,y+0.12,2.00,0.42,sz=16,bold=True,color=ORANGE,align=PP_ALIGN.CENTER)
        for j,(lb,v) in enumerate([("Esforço",horas),("Prazo",prazo)]):
            box(slide,7.50+j*1.35,y+0.70,1.25,0.68,BG_CARD)
            txt(slide,lb,7.60+j*1.35,y+0.76,1.05,0.20,sz=7,bold=True,color=GRAY_DIM)
            txt(slide,v, 7.50+j*1.35,y+0.96,1.25,0.32,sz=12,bold=True,color=WHITE,align=PP_ALIGN.CENTER)
        box(slide,7.30,y+1.50,5.30,0.46,BG_HEADER)
        txt(slide,f"Fat.: Kickoff {fat1}  ·  Script TIA {fat2}  ·  Aceite {fat3}",
            7.42,y+1.60,5.10,0.24,sz=7.5,color=MINT)
    box(slide,7.30,6.08,5.30,0.74,BG_HEADER)
    notas=["• Estimativa ±15% — confirmada após Discovery (06/04).",
           "• Rates: Especialista R$125/h · Pleno R$72/h · Lead TMO R$155/h ÷ 0.5155.",
           "• Fase 2: estimativa indicativa R$ 55.000–85.000 · detalhada após BC aprovado."]
    for i,n in enumerate(notas):
        txt(slide,n,7.40,6.16+i*0.20,5.10,0.18,sz=7.5,color=GRAY_DIM)

# ══════════════════════════════════════════════
# SLIDE 10 — PRÓXIMOS PASSOS
# ══════════════════════════════════════════════
def s10_proximos(prs):
    slide=blank(prs)
    header(slide,10,"Próximos Passos","Encaminhamentos acordados para início do projeto")
    box(slide,0.55,1.12,12.20,0.88,BG_MID)
    box(slide,0.55,1.12,12.20,0.05,ORANGE)
    txt(slide,"📋  Alinhamentos necessários antes do kickoff",
        0.75,1.20,11.80,0.28,sz=11,bold=True,color=WHITE)
    txt(slide,"Confirmações da Zurich que viabilizam o início do projeto na data acordada",
        0.75,1.52,11.80,0.26,sz=9,color=MINT)
    passos=[
        ("01",MINT,   "Confirmar se k6 está homologado no ambiente Zurich",
                      "Se não estiver → avaliar JMeter como alternativa",
                      "Adrian Kalczuk","06/04 — Crítico"),
        ("02",MINT,   "Confirmar disponibilidade de VM e configuração mínima",
                      "SO, CPU/RAM, conectividade com TIA/Sinistros e Azure Monitor",
                      "Adrian Kalczuk","06/04 — Crítico"),
        ("03",ORANGE, "Confirmar fluxos piloto de TIA e Sinistros",
                      "O fluxo mais simples de cada sistema para o script inicial",
                      "Henrique / Natalia","06/04 — Alto"),
        ("04",ORANGE, "Confirmar disponibilidade mínima de massa de dados",
                      "Dados suficientes para reexecução dos pilotos",
                      "Time técnico Zurich","06/04 — Alto"),
        ("05",VANILLA,"Alinhamento e aprovação da proposta",
                      "Confirmação do escopo, prazo e investimento pela Zurich",
                      "Henrique / Adrian","até 07/04"),
        ("06",VANILLA,"Envio da proposta formal com SoW detalhado",
                      "Statement of Work com cronograma e critérios de aceite",
                      "Foursys","até 08/04"),
    ]
    xs=[0.55,7.10]; ys=[2.18,3.30,4.42]
    for i,(num,ac,title,desc,resp,prazo) in enumerate(passos):
        col=i%2; row=i//2
        x=xs[col]; y=ys[row]
        box(slide,x,y,5.88,1.00,BG_CARD)
        box(slide,x,y,0.07,1.00,ac)
        nbadge(slide,num,x+0.15,y+0.12,sz=0.40,bg=ac)
        txt(slide,title,x+0.70,y+0.10,5.04,0.26,sz=10,bold=True,color=WHITE)
        txt(slide,desc, x+0.70,y+0.38,5.04,0.24,sz=8.5,color=MINT)
        txt(slide,f"▸ {resp}",x+0.17,y+0.68,3.00,0.22,sz=8,color=ORANGE)
        tc_p=RED_SOFT if "Crítico" in prazo else(ORANGE if "Alto" in prazo else GRAY_DIM)
        txt(slide,prazo,x+3.30,y+0.68,2.44,0.22,sz=8,bold=True,color=tc_p,align=PP_ALIGN.RIGHT)
    box(slide,0.55,5.62,12.20,0.06,ORANGE)
    box(slide,0.55,5.74,12.20,0.65,BG_MID)
    txt(slide,"💡  Nossa proposta",0.75,5.80,11.80,0.22,sz=9,bold=True,color=ORANGE)
    txt(slide,"Esta POC gera os insumos técnicos e financeiros para o Business Case — e abre o caminho para a Fase 2: expansão, padronização e Quality as a Service.",
        0.75,6.04,11.80,0.28,sz=9,italic=True,color=MINT)

def main():
    prs=new_prs()
    s1_capa(prs)
    s2_posicionamento(prs)
    s3_escopo(prs)
    s4_arquitetura(prs)
    s5_fluxo(prs)
    s6_premissas(prs)
    s7_cronograma(prs)
    s8_bc_fase2(prs)
    s9_investimento(prs)
    s10_proximos(prs)
    prs.save(OUT)
    print(f"Gerado: {OUT}")
    print(f"Slides: {len(list(prs.slides))}")
    print(f"Otimista:    {INV_OTIMISTA}")
    print(f"Conservador: {INV_CONSERVADOR}")

if __name__=="__main__":
    main()
