# Precificação dos Modelos de Contratação — Studio QA (CoE + Aceleradores)
> Documentação de referência para propostas ballpark | Perfis, Serviços e Aceleradores de IA

---

## 1. Objetivo e Escopo

Este documento consolida a **precificação oficial** dos modelos de contratação do **Studio QA Foursys** quando o escopo inclui **Centro de Excelência (CoE)** e **Serviços e Aceleradores de IA**.

**Conteúdo:** perfis do CoE (Rate Card), parâmetros comerciais, serviços incluídos, precificação do pacote de aceleradores, fórmulas, composição por modelo (Personalizado e Conectado), cronograma de faturamento e variáveis. Utilizado pelo QA Manson para gerar propostas ballpark e manter consistência entre ofertas.

**Arquivos relacionados:**
- `referencias/perfis-foursys-rate-card.csv` — Rate Card completo
- `referencias/premissas-foursys.md` — Premissas e itens fora do escopo
- `aceleradores/aceleradores-foursys.md` — Descrição dos 5 aceleradores

**Modelos precificados:** Personalizado e Conectado. Excelência (Staffing) não inclui CoE nem aceleradores.

**Divisão por modelo:** Este documento está organizado por modelo. Sempre que houver **tabela ou valor diferenciado**, as colunas ou subseções **Personalizado** e **Conectado** estão explícitas. Seções genéricas (parâmetros comerciais, fórmulas, serviços incluídos, origem da precificação) aplicam-se **aos dois**; as seções 3, 7, 9 e 10 trazem valores e composição **por modelo**.

---

## 2. Origem e Fundamentação da Precificação

Esta seção explica **como** os valores são obtidos e **como a Foursys pode fundamentar ou recalibrar** a precificação junto ao mercado e ao cliente.

### 2.1 Serviço CoE — Origem dos Valores

A precificação do **Serviço CoE** é **totalmente rastreável** e não depende de benchmark externo:

| Etapa | Fonte |
|-------|--------|
| Perfis e preço/hora | Rate Card Foursys (`referencias/perfis-foursys-rate-card.csv`): Head de QA → Gerente de Projetos Sr R$ 125/h, QA Leader TMO R$ 155/h, Analista de Testes Automatizados (QA) Sr R$ 95/h |
| Composição do time | Definida por modelo: Personalizado = Head 20% + TMO 50% + QA Lead 50%; Conectado = TMO 50% + QA Lead 30% |
| Horas/mês | 160 h úteis/mês × dedicação (ex.: 20% = 32 h, 50% = 80 h) |
| Base de cálculo | Soma (horas × preço/hora) no período (ex.: 6 meses) |
| Parâmetros comerciais | Impostos, Comissão, Liderança, MC (48,45% sobre o preço de venda) — definidos pela Foursys |
| Valor do serviço CoE | **Base ÷ 0,5155** (a base representa 51,55% do preço de venda) |

Ou seja: o valor do CoE vem **exclusivamente** do Rate Card oficial e dos parâmetros comerciais da empresa.

### 2.2 Pacote Aceleradores de IA — Origem dos Valores

Os valores do **Pacote Serviços e Aceleradores de IA** (R$ 30.000/mês Personalizado, R$ 26.000/mês Conectado) são **referenciais**. Eles:

- **Não** foram derivados de benchmark formal com grandes empresas de TI ou de pesquisa de preços de mercado.
- Foram definidos para compor um **valor total do serviço** coerente (CoE + aceleradores), diferenciar os modelos (Personalizado com maior suporte) e deixar explícito na proposta que serviços e aceleradores de IA são precificados, e não apenas a mão de obra do CoE.

Por isso este documento e as propostas indicam que os valores do pacote de aceleradores **podem ser ajustados** conforme política comercial (volume, prazo, primeiro contrato, múltiplos ambientes).

### 2.3 Como Fundamentar ou Recalibrar a Precificação

Sugestões para **justificar ou revisar** o valor do pacote de aceleradores (e eventualmente do serviço como um todo) perante o cliente ou internamente:

| Abordagem | Descrição |
|-----------|-----------|
| **Valor entregue (ROI)** | Usar os ganhos descritos em `aceleradores/aceleradores-foursys.md` (+10x cenários, +6x scripts, -95% setup, +70% cobertura, +80% visibilidade) para estimar a economia ou o ganho de capacidade do cliente (horas de QA evitadas, redução de bugs em produção). O preço do pacote pode ser uma fração desse valor gerado. |
| **Benchmark de mercado** | Pesquisar preços de ferramentas de QA com IA (licenças enterprise), ofertas de serviços de CoE ou QA premium de outras consultorias (quando disponíveis em RFPs ou materiais públicos) e plataformas de teste/aceleração. Ajustar a faixa do pacote para ficar alinhada ou posicionada em relação ao mercado. |
| **Custo + margem** | Estimar custo interno (licenças de IA, tempo de implantação e suporte, infraestrutura) e aplicar margem alvo; o preço de venda do pacote passa a ser um serviço com margem própria, não apenas “rate card”. |
| **Política comercial** | Definir faixas por tipo de cliente (porte, setor, primeiro contrato, multi-ambiente) e tratar os valores atuais como ponto de partida para negociação, não como fixos. |

Quando a Foursys adotar benchmark, custo-base ou política formal para o pacote de aceleradores, esta seção deve ser atualizada com a metodologia e a fonte dos valores.

---

## 3. Modelos de Contratação

| Modelo | CoE | Aceleradores de IA |
|--------|-----|--------------------|
| **Personalizado** | Sim (Head + TMO + QA Lead) | Habilitados |
| **Conectado** | Sim (TMO + QA Lead) | Habilitados |
| **Excelência (Staffing)** | Não | Não prometidos |

---

## 4. Perfis do CoE — Mapeamento ao Rate Card

| Papel no CoE | Perfil Foursys (Rate Card) | Senioridade | Preço/Hora (R$) | Usado em |
|--------------|----------------------------|-------------|-----------------|----------|
| **Head de QA** | Gerente de Projetos Sr / Tech Lead Sr | Sênior | 125,00 | **Só Personalizado** |
| TMO | QA Leader TMO | Especialista | 155,00 | Personalizado e Conectado |
| QA Lead Sênior | Analista de Testes Automatizados (QA) Sr | Sênior | 95,00 | Personalizado e Conectado |

*No modelo Personalizado, a liderança Foursys é **Head de QA** (não GP). “Gerente de Projetos Sr” é apenas o perfil do Rate Card usado para precificar essa atuação.*

**Alternativas (reduzem valor):** TMO → Analista de Testes (QA) Esp R$ 86/h; QA Lead → Analista de Testes Automatizados (QA) Pl R$ 72/h; Head → Gerente de Projetos Pl R$ 86/h.

---

## 5. Parâmetros Comerciais

| Parâmetro | % |
|-----------|---|
| Impostos | 23,86% |
| Comissão | 1,80% |
| Liderança | 5,16% |
| MC | 17,63% |
| **Total** | **48,45%** |

**Fórmula CoE:** Valor do serviço CoE = Base de cálculo (rate card × horas) ÷ 0,5155

---

## 6. Serviços Incluídos no Escopo Precificado

**Bloco 1 — Serviço CoE (governança, capacitação, operação):**
- Governança de QA: padrões, processos, métricas; alinhamento com negócio e TI.
- Capacitação: treinamento da SQAD e do cliente no uso dos aceleradores e boas práticas.
- Operação do CoE: coordenação TMO e QA Lead; implantação e operação dos aceleradores no dia a dia.
- Evidências e visibilidade: apoio a evidências de teste e uso do Dashboard (conforme escopo).
- *Preço:* base de cálculo (rate card × horas) ÷ 0,5155.

**Bloco 2 — Pacote Serviços e Aceleradores de IA:**
- Implantação e operação dos 5 aceleradores; configuração e integração ao fluxo do cliente.
- Uso dos aceleradores ao longo do contrato (valores por modelo na seção 7).

**Fora do escopo:** SQAD existente (contrato à parte); infraestrutura, licenças, ferramentas do cliente; itens listados em `premissas-foursys.md` (ex.: performance, segurança, UAT), salvo acordo em proposta.

---

## 7. Precificação do Pacote Aceleradores de IA

| Modelo | Valor/mês (R$) | 6 meses (R$) |
|--------|----------------|--------------|
| **Personalizado** | 30.000 | 180.000 |
| **Conectado** | 26.000 | 156.000 |

Valores referenciais; ajustáveis por política comercial (volume, prazo, primeiro contrato). Personalizado inclui maior suporte e governança sobre o pacote.

**Aceleradores incluídos no pacote:**

| # | Acelerador | Ganho principal |
|---|------------|-----------------|
| 01 | Pipeline Shift-Left | Metodologia preventiva em todo o ciclo |
| 02 | Engenharia de Gherkin com IA (Analista Gherkin + O Entrevistador) | +10x cenários/jornada |
| 03 | DataForge (massa de dados sintética) | +70% cobertura; massa em 1 dia |
| 04 | Agente Automatizador | +6x scripts/mês |
| 05 | Dashboard de Visibilidade QA | +80% visibilidade (5 KPIs) |
| 06 | QA4sysAccelerator (Interface Intelligence) | -95% tempo de setup; +6x produtividade; aprovado Cyber Security |

Detalhamento completo em `aceleradores/aceleradores-foursys.md`.

---

## 8. Fórmulas

- **Valor total do serviço** = Valor do serviço CoE + Pacote Aceleradores (no período)
- **Valor total/mês** = Valor total ÷ meses
- **Faturamento:** 20% (start) | 40% (após 1º mês) | 40% (entrega) — sobre valor total

---

## 9. Composição por Modelo (6 meses)

### Personalizado
- **CoE:** Head 20% (32h) R$ 125 + TMO 50% (80h) R$ 155 + QA Lead 50% (80h) R$ 95 → 192 h/mês, R$ 24.000/mês.
- Base 6 meses: R$ 144.000 → CoE R$ 279.340. Aceleradores: R$ 180.000. **Total: R$ 459.340** (~R$ 76.557/mês). Faixa: R$ 450k–470k.

### Conectado
- **CoE:** TMO 50% (80h) R$ 155 + QA Lead 30% (48h) R$ 95 → 128 h/mês, R$ 16.960/mês.
- Base 6 meses: R$ 101.760 → CoE R$ 197.402. Aceleradores: R$ 156.000. **Total: R$ 353.402** (~R$ 58.900/mês). Faixa: R$ 345k–360k.

---

## 10. Resumo e Cronograma

| Modelo | CoE (6m) | Aceleradores (6m) | Total (6m) | /mês |
|--------|----------|-------------------|------------|------|
| Personalizado | 279.340 | 180.000 | **459.340** | ~76.557 |
| Conectado | 197.402 | 156.000 | **353.402** | ~58.900 |

**Cronograma de Faturamento (20/40/40)** — sobre valor total do serviço:

| Parcela | % | Gatilho | Personalizado | Conectado |
|---------|---|---------|---------------|-----------|
| 1ª | 20% | Start (kick-off + assinatura) | R$ 91.868 | R$ 70.680 |
| 2ª | 40% | Após 1º mês de execução | R$ 183.736 | R$ 141.361 |
| 3ª | 40% | Entrega + aceite | R$ 183.736 | R$ 141.361 |

Condição de pagamento e prazo mínimo (6 meses): conforme `premissas-foursys.md`.

---

## 11. Variáveis

Troca de perfil, inclusão de QA Lead extra, duração (6 vs 12 meses), múltiplos ambientes e ajuste do pacote de aceleradores impactam o valor. Valores ballpark podem variar ±15%.

---

*Referência QA Manson | Studio QA Foursys | 02/03/2026*
