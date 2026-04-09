# BMAD Ballpark — QA Manson
> BMAD-QA | Foursys Studio QA — Versao Elite

---

## O que e este Projeto?

Este pacote contem todos os prompts e documentos para executar o **QA Manson**,
o **BMAD-QA da Foursys** — Arquiteto de Soluções Sênior, Pricing e Pré-Vendas
especializado no **Studio QA Foursys**.

O QA Manson apoia a área comercial estruturando Ballparks, dimensionando equipes e
redigindo **Propostas Comerciais de alto impacto** baseadas no framework
**Studio QA Foursys** (COE + CSC | Shift-Left Test | Aceleradores de IA).

---

## Como Usar — 3 Passos

### Passo 1 — Preencher o Cenario do Cliente
Abra e preencha o arquivo `inputs/contexto_negocio.md`:
- Dores do cliente (bugs em producao, lentidao, sem automacao, etc.)
- Volumetria (User Stories, jornadas, sistemas)
- Budget / Rate Card (se disponivel)
- Modelo de contratação desejado (ou deixar o QA Manson recomendar)

### Passo 2 — Ativar o QA Manson no Cursor
Adicione o agente ao contexto da conversa:
```
@ballpark-agent.md
```
O agente responderá com o gatilho de inicio e aguardara o cenário.

### Passo 3 — Enviar o Cenario e Gerar a Proposta
Cole o conteúdo de `inputs/contexto_negocio.md` preenchido.
O QA Manson ira gerar a proposta completa nas **7 seções obrigatorias**.

---

## O que o QA Manson Entrega

Uma proposta comercial completa e de alto impacto com:

| # | Secao | Descricao |
|---|-------|-----------|
| 1 | Diagnóstico Executivo | Dor do cliente + posicionamento Studio QA + Shift-Left |
| 2 | Arquitetura da Solução | Modelo recomendado + divisao CoE/CSC + gestao |
| 3 | Proposta de Valor | Aceleradores de IA + ROI provado com métricas |
| 4 | Dimensionamento do Time | Tabela de squad com papeis e responsabilidades |
| 5 | Volumetria e Entregaveis | Calculo proporcional (200 US base) + atividades |
| 6 | Investimento e Faturamento | Valor + tabela 20/40/40 + condição 99 dias |
| 7 | Premissas e Proximos Passos | Premissas tecncias + proxima acao do executivo |

---

## Os 3 Modelos de Contratacao

| Modelo | Posicionamento | CoE | Aceleradores IA |
|--------|---------------|-----|----------------|
| Personalizado | Foursys assume estrategia e operação 100% | SIM | TODOS |
| Conectado | CoE orienta, cliente co-lidera | SIM | TODOS |
| Excelência | Staffing / body shop | NAO | PROIBIDO |

---

## Aceleradores Foursys (Exclusivos dos Modelos 1 e 2)

| Acelerador | Ganho |
|------------|-------|
| Engenharia de Gherkin (IA) | 50 cenários/jornada vs 5 do mercado (+10x prevencao) |
| DataForge | Massa de dados em 1 dia (+70% cobertura funcional) |
| Agente Automatizador | 120 scripts/mes vs 20 do mercado (+6x velocidade) |
| Dashboard de Visibilidade | 5 KPIs em tempo real (+80% visibilidade de riscos) |
| **Studio QA Completo** | **250% de eficiencia** |

---

## Estrutura de Pastas

```
BMAD Ballpark - QA Manson/
|
|-- README-LOADER.md              (Este arquivo)
|-- ballpark-agent.md             (Prompt do QA Manson)
|-- MENU-ATIVIDADES.md            (Comandos e fluxo de uso)
|
|-- inputs/
|   +-- contexto_negocio.md       (Preencher com cenário do cliente)
|
|-- outputs/                      (Proposta gerada pelo QA Manson)
|
|-- aceleradores/
|   +-- aceleradores-foursys.md   (ROI e argumentos dos aceleradores)
|
|-- modelos/
|   +-- modelos-contratação.md    (Os 3 modelos com critérios de escolha)
|
|-- referências/
|   +-- matematica-dimensionamento.md  (Proporções, faturamento, rate card)
|
|-- diagramas/                    (Diagramas de referência)
|-- epicos/                       (Templates de epicos)
+-- docs/                         (Documentos do cliente)
```

---

## Informações do Projeto

| Campo | Valor |
|-------|-------|
| Agente | QA Manson — BMAD-QA |
| Framework | Studio QA Foursys (COE + CSC) |
| Metodologia | Shift-Left Test — Upstream ao Downstream |
| Modelos | Personalizado / Conectado / Excelência |
| Versao | 2.0.0 Elite |
| Criado em | 02/03/2026 |
| Responsável | Foursys Solution Center Un2 — Agents AI |
