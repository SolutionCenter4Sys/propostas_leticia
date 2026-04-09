# Proposta Ballpark — Odontoprev
> QA Manson | Studio QA Foursys | Versão Elite
> Modelos Apresentados: Personalizado + Conectado
> Data: 02/03/2026 | Confidencial

---

## Contexto Atual do Cliente (Premissa Confirmada)

| Situação | Descrição |
|----------|------------|
| **SQAD Foursys em operação** | A Odontoprev **já possui** uma Squad Foursys alocada, com QAs da Foursys atuando no dia a dia dos projetos |
| **Contratação de CoE** | O cliente **não possui** nenhuma contratação de **Centro de Excelência (CoE)** — ou seja, não há hoje governança Foursys, padrões de teste, nem uso dos aceleradores de IA |
| **Interesse do cliente** | A Odontoprev tem **interesse em adquirir os aceleradores e soluções de IA** do Studio QA Foursys, para elevar a maturidade e a produtividade do time de QA existente |

**Implicação para a proposta:** A oferta é de **adição da camada CoE + Aceleradores/IA** sobre a estrutura atual. O contrato da SQAD existente (QAs) permanece inalterado; o novo escopo é exclusivamente **CoE + implantação e operação dos 5 aceleradores de IA**.

### Estrutura da proposta por modelo de contratação

Toda a documentação abaixo está **dividida por modelo**: **Personalizado** e **Conectado**. Use esta tabela como índice rápido.

| Aspecto | Modelo Personalizado | Modelo Conectado |
|---------|----------------------|------------------|
| **Quem lidera a estratégia de QA** | Foursys (Head + TMO) | Foursys CoE orienta; Odontoprev (GP) co-lidera |
| **Quem direciona o dia a dia da SQAD** | Foursys ou combinado com cliente | GP Odontoprev |
| **Time CoE (novo)** | Head 20% + TMO 50% + QA Lead 50% (~1,2 FTE) | TMO 50% + QA Lead 30% (~0,8 FTE) |
| **Valor total do serviço (6 meses)** | R$ 459.340 (faixa R$ 450k–470k) | R$ 353.402 (faixa R$ 345k–360k) |
| **Ideal quando** | Cliente quer delegar governança e direção técnica à Foursys | Cliente quer aceleradores mantendo controle operacional com seu GP |

### Convenção documental — Divisão por modelo

A documentação desta proposta está organizada em **conteúdo comum** e **conteúdo por modelo**:

| Tipo | Descrição | Onde aparece |
|------|-----------|--------------|
| **Comum** | Aplica-se igualmente aos dois modelos (Personalizado e Conectado). | Seção 1 (diagnóstico); blocos “comum aos dois modelos” nas demais seções. |
| **Por modelo** | Diferenças explícitas entre Personalizado e Conectado: responsabilidades, time CoE, investimento, premissas específicas. | Seção 2 (subseções por modelo); Seções 3 e 4 (colunas “quem lidera” e Time CoE); Seção 5 (bloco “Por modelo”); Seção 6 (investimento e parcelas); Seção 7 (matriz comparativa). |

*Sempre que não houver subseção ou coluna “Modelo Personalizado” / “Modelo Conectado”, o texto aplica-se aos dois.*

---

## Seção 1 — Análise de Contexto (Diagnóstico Executivo)

### Visão Geral

A **Odontoprev** é a maior operadora de benefícios odontológicos do Brasil, com mais de 7 milhões de beneficiários, listada na B3 e regulada pela ANS. Sua operação de TI suporta um ecossistema crítico e altamente integrado: gestão de beneficiários, sinistros, reembolsos, credenciamento de rede, faturamento, atendimento digital e compliance regulatório contínuo.

**Situação atual de QA:** Existe Squad Foursys (SQAD) com QAs alocados; não há CoE — sem governança centralizada, padrões unificados nem uso de aceleradores de IA. O cliente deseja adotar os aceleradores e IAs do Studio QA para ganhar velocidade, cobertura e visibilidade sem necessariamente aumentar o número de pessoas na operação.

### Desafios

- **Regulatório e Segurança:** Ambiente ANS e LGPD exige rastreabilidade, evidências de teste e aprovação de ferramentas por Cyber Security
- **Legado e Complexidade:** Múltiplos sistemas e portais (Portal do Beneficiário, Portal do Dentista, Backoffice) com componentes complexos (iFrames, Shadow DOM)
- **Prazo e Time-to-Market:** Ciclos de release pressionados; homologação manual concentrada no final do ciclo
- **Cobertura:** Baixa cobertura de automação e de cenários Upstream; requisitos ambiguos gerando bugs descobertos tarde

### Pontos Críticos (Risco de Falha)

- Regressão em módulos críticos (sinistros, faturamento, beneficiário) a cada release por falta de suite automatizada robusta
- Falta de evidência formal de QA por jornada para auditorias ANS
- Visibilidade gerencial limitada para tomada de decisão e priorização
- Potencial da SQAD não explorado por ausência de metodologia e ferramentas de IA

### Estratégia de Resolução

O **Studio QA Foursys** ataca o problema **adicionando a camada de CoE e os 5 aceleradores de IA** sobre a SQAD já existente: governança, padrões e ferramentas (Analista Gherkin, DataForge, Agente Automatizador, QA4sysAccelerator, Dashboard) que multiplicam a eficiência. Abordagem **Shift-Left Test**, do Upstream ao Downstream.

> **Prova de conceito:** Em operações similares no setor de saúde suplementar, a adição de CoE + aceleradores sobre um time de QA existente reduziu o ciclo de homologação em 40% e aumentou a cobertura de regressão automatizada de 12% para 68% em 4 meses.

---

## Seção 2 — Desenho da Solução e Arquitetura Foursys

### Cenário comum: SQAD Existente + Novo Contrato CoE + Aceleradores

A proposta **não substitui** a SQAD Foursys já em operação. Ela **adiciona:** (1) **Camada CoE** (Head de QA e/ou TMO) para governança, padrões e implantação dos aceleradores; (2) **5 Aceleradores de IA**, implantados e operados pelo CoE e utilizados pela **SQAD já alocada**. O novo contrato é exclusivamente **CoE + Aceleradores**. A diferença entre os modelos está em **quem lidera a estratégia e o dia a dia** — detalhado abaixo por modelo.

---

### Modelo Personalizado — Arquitetura e Responsabilidades

**Característica:** Foursys assume a **estratégia e a operação** de QA. Odontoprev aprova e valida; a direção técnica e a governança são da Foursys.

| Responsabilidade | Foursys | Odontoprev |
|------------------|---------|------------|
| Estratégia de QA e Governança | **Foursys** (Head QA + CoE) define e executa | Aprova e valida |
| Padrões, Metodologias e Processos | **Foursys CoE** define e implanta | Participa nos alinhamentos |
| Operação e Execução dos Testes | **SQAD Foursys** (já existente) sob **direção do CoE** | Fornece acesso e contexto |
| Aceleradores de IA | **Foursys CoE** implanta e opera; SQAD utiliza | Disponibiliza ambiente (DEV/QA) |
| Gestão Financeira do Projeto CoE | **Head de QA (Foursys)** | Aprova marcos de pagamento |
| Reporting Executivo | **TMO Foursys** produz e entrega | Recebe e valida |

**Torres:** CoE (nova contratação) + CSC (SQAD já existente — sem custo adicional nesta proposta). **Direção do dia a dia da SQAD:** Foursys (CoE) ou combinado com o cliente.

---

### Modelo Conectado — Arquitetura e Responsabilidades

**Característica:** **Gestão compartilhada**. O CoE Foursys orienta tecnicamente; o **GP Odontoprev** lidera a operação e direciona a SQAD.

| Responsabilidade | Foursys | Odontoprev |
|------------------|---------|------------|
| Estratégia Técnica de QA | **Foursys CoE** orienta e propõe | **GP Odontoprev** co-define e decide |
| Padrões e Metodologias | **Foursys CoE** propõe e capacita | Co-define e aprova |
| Operação e Execução dos Testes | **SQAD Foursys** (já existente) sob **direção do GP Odontoprev** | **GP Odontoprev** direciona a squad |
| Aceleradores de IA | **Foursys CoE** implanta e capacita; SQAD utiliza | Disponibiliza ambiente |
| Gestão Operacional | **CoE** = só técnica (padrões, ferramentas) | **GP Odontoprev** = operacional (prioridades, alocação) |
| Reporting | **Foursys CoE** entrega dados e KPIs | **GP Odontoprev** consolida e reporta à área |

**Torres:** CoE (nova contratação). **Direção do dia a dia da SQAD:** sempre **GP Odontoprev**. Odontoprev mantém controle operacional sobre a SQAD.

*Opcional:* Diagrama de solução (C4) pode ser gerado em artefato HTML conforme necessidade do projeto.

---

## Seção 3 — Estimativa Inicial (Épicos), Volumetria e Proposta de Valor

Os **5 aceleradores** e a **volumetria base** (400 US/ciclo) são **iguais nos dois modelos**. O que muda é **quem lidera** cada épico e cada tipo de atividade (Personalizado = Foursys; Conectado = CoE orienta, GP Odontoprev decide/coordena operação).

### Épicos / Macro-Entregas — Responsabilidade por modelo

| # | Épico | Descrição | Modelo Personalizado (quem lidera) | Modelo Conectado (quem lidera) |
|---|------|-----------|-----------------------------------|--------------------------------|
| EP01 | Diagnóstico e Setup | Alinhamento com SQAD, ambientes, aprovações de segurança para aceleradores | **Foursys** (TMO + Head) | **Foursys CoE** (TMO + QA Lead); GP Odontoprev participa |
| EP02 | Implantação dos 5 Aceleradores | Instalação e configuração dos 5 aceleradores, integração com SQAD | **Foursys CoE** (TMO + QA Lead) | **Foursys CoE** (TMO + QA Lead); GP valida prioridades |
| EP03 | Padrões e Capacitação | Definição de padrões de teste, capacitação da SQAD no uso das IAs | **Foursys CoE** define e ministra | **Foursys CoE** propõe e ministra; GP Odontoprev aprova padrões |
| EP04 | Operação e Governança | Operação contínua dos aceleradores, métricas, compliance ANS, reportes | **Foursys TMO** opera e reporta ao cliente | **Foursys TMO** opera e entrega dados; **GP Odontoprev** consolida reportes |
| EP05 | Homologação e Evidências | Documentação e evidências para auditoria, entrega formal | **Foursys CoE** produz e entrega | **Foursys CoE** produz; **GP Odontoprev** valida e entrega formalmente |

### Volumetria e Entregáveis Estimados

**Premissa de volumetria:** 400 User Stories por ciclo (15 squads x ~27 US/sprint quinzenal). Validar com o cliente.

| Métrica | Base Foursys (200 US) | Estimativa Odontoprev (400 US) |
|---------|-----------------------|-------------------------------|
| User Stories | 200 | 400 |
| Gherkins Gerados | 625 | 1.250 |
| Cenários Executados | 240 | 480 |
| Retestes / Bugs | 72 | 144 |

**Atividades-chave por ciclo:** Validação de US (400 US/ciclo), Desenho de Gherkins via IA (1.250/ciclo), Cenários Executados (480/ciclo), Automação de Regressão (120 scripts/mês), Retestes (~144/ciclo), Reports de QA (2/mês).

### Volumetria e Entregáveis Detalhados por Atividade

Premissa: **400 US por ciclo** (15 squads × ~27 US/sprint quinzenal). Ciclo = 1 sprint (2 semanas). Contrato de 6 meses ≈ 12 sprints.

#### Upstream (antes e durante o desenvolvimento)

| # | Atividade | Descrição | Unidade | Volumetria Odontoprev (por ciclo) | Responsável | Entregável |
|---|-----------|-----------|---------|-----------------------------------|-------------|------------|
| 1 | Validação de User Stories | Análise e refinamento das US antes do dev; critérios de aceite e riscos | US validadas | 400 | SQAD (com critérios CoE) | US com critérios de aceite documentados |
| 2 | Desenho de Gherkins (IA) | Geração de cenários BDD (Given/When/Then) via Analista Gherkin + O Entrevistador | Gherkins gerados | 1.250 | SQAD + CoE (ferramenta) | Repositório de Gherkins por jornada/sprint |
| 3 | Priorização de jornadas | Definição das jornadas críticas e ordem de cobertura (Reembolso, Credenciamento, Carne, etc.) | Jornadas priorizadas | 8–12/mês | CoE (TMO/Lead) | Matriz de prioridade e roadmap de cobertura |
| 4 | Massa de dados (DataForge) | Geração de massa sintética para testes (1 dia por demanda) | Massas geradas | sob demanda (picos) | CoE + SQAD | Conjuntos de dados sintéticos LGPD-compliant |

#### Execução de testes

| # | Atividade | Descrição | Unidade | Volumetria Odontoprev (por ciclo) | Responsável | Entregável |
|---|-----------|-----------|---------|-----------------------------------|-------------|------------|
| 5 | Execução de cenários (manual + automação) | Execução dos casos de teste (funcional, regressão) | Cenários executados | 480 | SQAD | Evidências de execução, status por US |
| 6 | Retestes / bugs | Re-execução após correção de defeitos | Retestes | 144 | SQAD | Registro de retestes e fechamento de bugs |
| 7 | Automação de regressão (Agente Automatizador) | Criação e manutenção de scripts de automação | Scripts/mês | 120 | SQAD (orientada pelo CoE) | Scripts (Cypress/Playwright/Robot/Selenium) na suite de regressão |
| 8 | Setup de projetos de automação (QA4sysAccelerator) | Configuração inicial de projeto de automação (elementos, framework) | Setups/mês | 4–8 (conforme novas jornadas) | SQAD | Projeto .zip (estrutura + documentação) por framework |

#### Governança, métricas e compliance

| # | Atividade | Descrição | Unidade | Volumetria Odontoprev | Responsável | Entregável |
|---|-----------|-----------|---------|------------------------|-------------|------------|
| 9 | Reports de QA | Relatórios de cobertura, defeitos e progresso por sprint | Reports/mês | 2 | TMO / QA Lead | Relatório quinzenal (cobertura, defect rate, MTTR) |
| 10 | Dashboard de visibilidade | Atualização e análise dos 5 KPIs (Defect Rate, Cobertura, MTTR, Regressão, Velocidade) | Acesso contínuo | 1 dashboard ativo | CoE (TMO) | Dashboard com 5 KPIs em tempo real |
| 11 | Evidências para auditoria ANS | Rastreabilidade e documentação para auditorias regulatórias | Pacotes/entrega | 1 por marco de homologação | CoE + SQAD | Pacote de evidências (cenários × US × releases) |
| 12 | Capacitação da SQAD | Treinamentos no uso dos aceleradores (Gherkin, DataForge, Agente, QA4sysAccelerator) | Turmas/sessões | 4–6 sessões no projeto | CoE (QA Lead / TMO) | Material + sessões realizadas (lista de presença, gravações) |

#### Resumo consolidado por tipo (6 meses)

| Tipo de atividade | Total estimado (6 meses) | Observação |
|-------------------|--------------------------|-------------|
| US validadas | ~4.800 | 400 US × 12 sprints |
| Gherkins gerados | ~15.000 | 1.250 × 12 sprints |
| Cenários executados | ~5.760 | 480 × 12 sprints |
| Retestes | ~1.728 | 144 × 12 sprints |
| Scripts de automação (novos) | ~720 | 120/mês × 6 meses |
| Reports de QA | 12 | 2/mês × 6 meses |
| Pacotes de evidências ANS | 2–3 | Por marco de homologação acordado |

**Quem lidera / executa por modelo (resumo):**

| Atividade (nº) | Modelo Personalizado | Modelo Conectado |
|----------------|---------------------|------------------|
| 1–2 (Validação US, Gherkins) | SQAD executora; **CoE Foursys** define critérios e prioridades | SQAD executora; **CoE** orienta; **GP Odontoprev** prioriza com CoE |
| 3 (Priorização jornadas) | **Foursys Head/TMO** | **GP Odontoprev** com suporte CoE |
| 4 (Massa DataForge) | **CoE** coordena; SQAD consome | **CoE** coordena; SQAD consome |
| 5–8 (Execução, retestes, automação, setup) | **SQAD** executa sob direção **CoE Foursys** | **SQAD** executa sob direção **GP Odontoprev** (CoE suporta ferramentas) |
| 9–10 (Reports, Dashboard) | **TMO Foursys** produz e entrega | **TMO Foursys** produz dados; **GP Odontoprev** consolida e apresenta |
| 11–12 (Evidências ANS, Capacitação) | **CoE Foursys** | **CoE Foursys** (entrega técnica); GP valida evidências |

A SQAD existente executa as atividades 1, 2, 5, 6, 7 e 8 em **ambos** os modelos; a diferença é quem **direciona** a SQAD (Personalizado = Foursys; Conectado = GP Odontoprev).

### Proposta de Valor e Aceleradores de IA

Ambos os modelos habilitam os **5 aceleradores** do Studio QA Foursys:

- **Analista Gherkin + O Entrevistador:** 5 → 50 cenários por jornada (+10x prevenção). Jornadas criticas (Reembolso, Credenciamento, Carne) cobertas com centenas de cenários antes do codigo.
- **DataForge:** Massa sintetica em 1 dia, 100% local, LGPD-compliant. +70% cobertura funcional.
- **Agente Automatizador:** 120 scripts/mês vs 20 manual (+6x). Suite de regressão nos módulos core em 2-3 meses.
- **QA4sysAccelerator:** Setup de automação 2-3 dias → 5 minutos (-95%); erros de config -90%; suporte iFrames/Shadow DOM; multi-framework (Cypress, Playwright, Robot, Selenium); aprovado em Cyber Security (FAN); documentação automática para ANS.
- **Dashboard de Visibilidade:** 5 KPIs em tempo real; +80% visibilidade de riscos; trilha para auditoria ANS.

### ROI Consolidado

| Métrica | Mercado Atual | Com Studio QA Foursys | Ganho |
|---------|--------------|----------------------|-------|
| Cenários por jornada | 5 | 50 | +10x prevenção |
| Scripts de automação/mês | 20 | 120 | +6x velocidade |
| Setup de projeto de automação | 2-3 dias | 5 minutos | -95% setup |
| Erros de configuração | Alta incidência | -90% | 90% menos erros |
| Cobertura com massa de dados | ~30% | +70% | +133% cobertura |
| Visibilidade de riscos | Ad hoc | 5 KPIs contínuos | +80% visibilidade |
| **Eficiência geral** | **Base** | — | **250%** |

---

## Seção 4 — Fases, Responsabilidades e Dimensionamento do Time

**Premissa:** As fases do projeto (Diagnóstico, Implantação, Padrões/Capacitação, Operação) são **as mesmas** nos dois modelos. A diferença está em **quem lidera** cada fase e **quem direciona a SQAD** — detalhado abaixo por modelo.

### Fases do Projeto — Liderança por modelo

| Fase | Descrição / Entregáveis | Duração | Modelo Personalizado (quem lidera) | Modelo Conectado (quem lidera) |
|------|--------------------------|---------|------------------------------------|---------------------------------|
| **Fase 1** — Diagnóstico e Setup | Alinhamento, aprovações TI/Segurança, acesso a ambientes. Entregável: termo de kick-off, aprovações documentadas | 2–3 semanas | **Foursys** (TMO + Head) | **Foursys CoE** (TMO + QA Lead); GP Odontoprev participa |
| **Fase 2** — Implantação dos Aceleradores | Instalação e configuração dos 5 aceleradores, integração com SQAD. Entregável: aceleradores em operação, documentação técnica | 6–8 semanas | **Foursys CoE** (TMO + QA Lead) | **Foursys CoE** (TMO + QA Lead); GP valida prioridades de implantação |
| **Fase 3** — Padrões e Capacitação | Definição de padrões, treinamento da SQAD. Entregável: padrões publicados, turmas realizadas | 3–4 semanas | **Foursys CoE** define e ministra | **Foursys CoE** propõe e ministra; GP Odontoprev aprova padrões |
| **Fase 4** — Operação e Homologação | Operação contínua, métricas, evidências ANS, entrega formal. Entregável: dashboard ativo, relatórios, pacote de homologação | Restante do contrato (6 meses) | **Foursys TMO** opera e reporta; Foursys entrega homologação | **TMO** opera e entrega dados; **GP Odontoprev** consolida reportes e entrega formalmente |

### Critérios de decisão por modelo

| Decisão | Modelo Personalizado | Modelo Conectado |
|---------|----------------------|------------------|
| Definir estratégia de QA | **Foursys** (Head/TMO) | Foursys CoE orienta; **cliente co-define** |
| Priorizar jornadas de teste | **Foursys** com validação do cliente | **GP Odontoprev** com suporte CoE |
| Aprovar instalação de ferramentas | Odontoprev (TI/Segurança) — *igual nos dois* | Odontoprev (TI/Segurança) |
| Direcionar dia a dia da SQAD | **Foursys** ou cliente (negociado) | **GP Odontoprev** (sempre) |

### Dimensionamento do Time CoE — Por modelo

O dimensionamento abaixo refere-se **apenas ao que é NOVO**: a camada CoE. A **SQAD existente** permanece sob contrato atual em **ambos** os modelos.

---

#### Modelo Personalizado — Time CoE

| Papel | Dedicação | Responsabilidade no Projeto Odontoprev |
|-------|-----------|---------------------------------------|
| Head de QA | 20% | Estratégia de QA, governança, interface executiva com Odontoprev |
| TMO (Test Mgmt Officer) | 50% | Coordenação técnica, métricas, compliance ANS, implantação e operação dos aceleradores |
| QA Lead Sênior | 50% (opcional) | Implantação dos aceleradores na SQAD, revisão de Gherkins, capacitação |
| **TOTAL NOVO** | **~1,2 FTE** | CoE completo; SQAD é direcionada por Foursys (ou combinado) |

---

#### Modelo Conectado — Time CoE

| Papel | Dedicação | Responsabilidade no Projeto Odontoprev |
|-------|-----------|---------------------------------------|
| TMO (Test Mgmt Officer) | 50% | Orientação técnica, padrões CoE, implantação e suporte aos aceleradores |
| QA Lead Sênior | 30% (opcional) | Capacitação da SQAD no uso das IAs, revisão de processos |
| **TOTAL NOVO** | **~0,8 FTE** | CoE enxuto; **gestão operacional e direção da SQAD** ficam com o **GP Odontoprev** |

*Opcional (ambos os modelos):* Reforço operacional (ex.: +1 QA automação) pode ser cotado em aditivo.

---

## Seção 5 — Premissas e Escopo

O escopo **funcional e não funcional** (5 aceleradores, governança, capacitação, evidências ANS, dashboard, LGPD/ANS) é **o mesmo** nos dois modelos. A diferença está em **quem assume a governança e a direção operacional** (ver Seções 2 e 4). As **premissas completas da Foursys** estão em `referencias/premissas-foursys.md`. Abaixo: escopo e premissas **comuns** e, em seguida, o que é **específico por modelo**.

---

### Parte comum aos dois modelos

#### Escopo Funcional (comum)

- Governança e padrões de QA definidos pelo CoE Foursys (quem decide: ver “Por modelo” abaixo)
- Implantação e operação dos 5 aceleradores de IA (Analista Gherkin, DataForge, Agente Automatizador, QA4sysAccelerator, Dashboard de Visibilidade)
- Capacitação da SQAD Foursys já alocada no uso das ferramentas e metodologias
- Documentação e evidências de teste compatíveis com auditoria ANS
- Utilização dos aceleradores pela SQAD existente (e, se aplicável, por outros QAs do cliente conforme combinado)

#### Escopo Não Funcional (comum)

- Rastreabilidade e métricas de qualidade (Dashboard com 5 KPIs)
- Segurança: arquitetura local-first e zero comunicação externa dos aceleradores; aprovação pelo time de Cyber Security/TI da Odontoprev quando exigido
- Compliance LGPD (massa de dados sintética, sem dados reais de beneficiários) e ANS (evidências de teste)

#### Fora de Escopo (comum)

- Contrato da SQAD Foursys já existente (valor e gestão da squad atual)
- Reforço operacional adicional (mais QAs) — cotável em aditivo
- Desenvolvimento de software ou infraestrutura do cliente (apenas uso de ambientes DEV/QA fornecidos)
- Projetos ou sistemas fora do acordo de escopo do CoE

**Itens fora do escopo das contratações de QA Foursys** (lista completa em `referencias/premissas-foursys.md`):

- Validação de arquitetura/design; validação de performance (stress, carga, volume); testes de segurança (vulnerabilidade, SQL, XSS); testes de usabilidade/UX e acessibilidade; testes de compatibilidade de browser exploratórios
- Gerenciamento de logs e monitoramento; validação de banco de dados (estrutura, integridade); validação de integração com terceiros (APIs, webhooks); validação de dados sensíveis e LGPD
- Apoio à certificação/homologação conduzida pelo cliente; análise e resolução de defeitos (causa raiz e correções); documentação de processos e procedimentos operacionais
- Definição de estratégia de testes (escopo, plano, ambiente) — *nesta proposta, o CoE define padrões e governança conforme escopo*
- Treinamento de equipes — *exceto capacitação da SQAD no uso dos aceleradores, que está no escopo*
- Execução/manutenção de testes automatizados — *exceto o previsto no escopo CoE + aceleradores (orientação e ferramentas)*
- UAT/homologação final pelo cliente; suporte a produção; geração de evidências detalhadas (prints, logs); análise de dados de produção

*Nesta proposta, estão **no escopo**: governança e padrões pelo CoE, implantação e operação dos 5 aceleradores, capacitação da SQAD no uso das IAs, documentação e evidências compatíveis com auditoria ANS (conforme escopo funcional).*

#### Premissas Técnicas (comuns)

**Premissas Foursys para contratações de QA** (detalhes em `referencias/premissas-foursys.md`): (a) Não se contempla validação de arquitetura e design das soluções; (b) documentação de apoio à equipe de QA (casos de teste, scripts de automação, dados de massa) deve ser fornecida pelo **Cliente**; (c) criação e manutenção de ambientes de teste (Homologação, QA) e criação de usuários para acesso são de responsabilidade do **Cliente**; (d) configuração e manutenção de dados de teste e massa de dados são do **Cliente**; (e) ambientes de teste devem estar **disponíveis e com dados saneados** antes do início das atividades de QA; (f) ferramentas para automação de testes são de responsabilidade do **Cliente**.

**Premissas específicas desta proposta (CoE + Aceleradores):**

1. **Instalação de IAs e Aceleradores:** Odontoprev permite a instalação dos produtos Foursys em ambiente seguro e segregado
2. **QA4sysAccelerator:** Aprovação da extensão Chrome por Cyber Security/TI — arquitetura 100% local-first (zero cloud), aprovada em seguradoras (FAN)
3. **Acesso a Ambientes:** Acesso a ambientes DEV/QA com dados sintéticos ou ambiente isolado (ambientes providos e mantidos pela Odontoprev)
4. **Disponibilidade do Cliente:** Ao menos 1 Tech Lead ou PO disponível para alinhamentos semanais (2h/semana); integração do CoE com o GP ou gestor de QA. *Exigência adicional no Conectado: ver “Por modelo” abaixo.*
5. **Repositório e Documentação:** Acesso ao repositório de código e documentação técnica desde o kick-off
6. **Volumetria:** Proposta baseada em 400 US/ciclo — ajuste de escopo mediante confirmação

#### Premissas de Negócio (comuns)

7. **LGPD:** Processamento de massa via DataForge e local; dados sintéticos sem exposição de dados reais
8. **Compliance ANS:** Rastreabilidade e documentação gerada desde o primeiro dia, compatível com auditorias ANS

---

### Parte por modelo (Personalizado vs Conectado)

| Aspecto | Modelo Personalizado | Modelo Conectado (compartilhado) |
|---------|---------------------|----------------------------------|
| **Governança e padrões de QA** | Foursys (Head de QA + CoE) **define e executa**; Odontoprev aprova e valida | Foursys CoE **propõe e capacita**; Odontoprev (GP) co-define, decide e aprova |
| **Quem direciona o dia a dia da SQAD** | Foursys (CoE) ou combinado com cliente | **GP Odontoprev** — direção operacional obrigatória |
| **Disponibilidade exigida do cliente** | 1 Tech Lead ou PO para alinhamentos (2h/semana) | O mesmo + **GP Odontoprev disponível** para direcionar a SQAD (prioridades, alocação) |
| **Time CoE (precificação)** | Head 20% + TMO 50% + QA Lead 50% (~1,2 FTE) | TMO 50% + QA Lead 30% (~0,8 FTE), sem Head |
| **Valor do serviço (6 meses)** | R$ 459.340 (faixa R$ 450k–470k) | R$ 353.402 (faixa R$ 345k–360k) |

*Detalhes de responsabilidades: Seção 2. Valores e cronograma: Seção 6.*

#### Premissas de Precificação (por modelo)

9. **Rate Card:** Valores conforme Seção 6 e `referencias/precificacao-modelos-contratacao-qa.md`. **Personalizado:** Head + TMO + Lead. **Conectado:** TMO + Lead (sem Head).
10. **Duração:** Contrato mínimo de 6 meses para CoE + aceleradores (ambos os modelos). Vigência de 6 meses; renegociação ou cancelamento deve ser formalizada com **30 dias de antecedência** do término; na ausência de manifestação, renovação automática nas condições e reajustes acordados.
11. **Reajuste:** Condições de reajuste conforme política comercial Foursys e negociação.

---

### Premissas Foursys (comuns) — Alterações de Escopo e Valores (ballpark)

- O projeto está precificado com base nas **informações e requisitos disponíveis** até a data da proposta. Qualquer **alteração, inclusão ou exclusão de escopo** após a aprovação estará sujeita a **reavaliação de custo e cronograma** e deverá ser **formalizada por Aditivo Contratual**.
- A Foursys entrega apenas os **serviços descritos e acordados** nesta proposta; não estão inclusos serviços ou atividades não explicitamente detalhados.
- Os **valores da Seção 6** são **estimativas (ballpark)** e podem variar em até **±15%** em função da validação final do escopo detalhado e das especificações técnicas; representam **faixa de investimento esperada**, não preço fechado.
- **Volumetria (Seções 3 e 4):** Baseada na experiência Foursys em projetos similares e nas informações da Odontoprev. Divergências significativas nas volumetrias reais podem impactar cronograma e custo.

### Premissas Foursys (comuns) — Responsabilidades da Odontoprev

- Para a execução dos serviços, é fundamental que a **Odontoprev** forneça **acessos, informações, ambientes e recursos** necessários, conforme o cronograma do projeto. Indisponibilidade ou atraso na disponibilização pode **impactar cronograma e custo**.
- A Odontoprev é responsável por **validar as entregas** no prazo acordado. Atrasos na validação ou descumprimento de SLAs (remoção de impedimentos, verificação de entregas, priorização do backlog de aprovações) podem impactar o cronograma. A Foursys **não se responsabiliza** por atrasos causados por indisponibilidade do cliente, de terceiros ou de infraestrutura não fornecida pela Foursys.
- A Odontoprev deve disponibilizar um **ponto focal** (Product Owner/Sponsor ou GP) para aprovação e acompanhamento das entregas e garantir acesso aos ambientes e sistemas necessários.

### Premissas Foursys (comuns) — Modelo de Execução, Despesas e Infraestrutura

- **Execução:** Projeto em formato **Squad**, com gestão e acompanhamento da Foursys; metodologia ágil (Scrum/Kanban) e ferramentas de gestão (Jira/Azure DevOps). Equipe em **colaboração remota**; reuniões presenciais conforme necessidade, podendo gerar **custos adicionais de deslocamento**.
- **Despesas extras:** A proposta **não inclui** despesas com locomoção, estadias, refeições ou traslados para prestação em **localidades distintas da sede do cliente**. Qualquer despesa extra deve ser **previamente aprovada por escrito** (valor, forma de reembolso/faturamento, prazo). Licenças de software, assinaturas ou ferramentas específicas serão **negociadas e contratadas separadamente**.
- **Infraestrutura:** Não estão inclusos no escopo a responsabilidade ou o fornecimento de **infraestrutura, licenças de software de terceiros, ferramentas específicas do cliente** (ex.: Jira, Confluence) e itens não expressamente descritos na proposta. O cliente deve garantir ambiente pronto e operacional para o início dos trabalhos.

### Premissas Foursys (comuns) — Cancelamento, Transição e Absorção

- **Cancelamento:** O contrato pode ser rescindido por qualquer das partes, a qualquer tempo. Notificação **por escrito**, com **30 (trinta) dias de antecedência**. Caso a rescisão ocorra **antes do término** do prazo estabelecido, o **valor integral restante** referente aos meses não utilizados será **devido e faturado imediatamente**. Será garantido período de **transição de 30 dias** para passagem de conhecimento e encerramento das atividades.
- **Absorção de profissionais:** Durante o projeto, a Odontoprev fica **proibida** de absorver (contratar) profissionais da Foursys alocados no projeto. Em caso de absorção, aplica-se **penalidade**: 6 (seis) vezes o valor total do projeto dividido pelo número de meses de contrato, pelo perfil absorvido. Absorção só após **mínimo de 3 meses**, com **aprovação prévia formal da Foursys** e aplicação da multa.

### Premissas Foursys (comuns) — Garantia, Sigilo e Propriedade Intelectual

- **Garantia:** Período de **20 (vinte) dias corridos** para correção de erros/inconsistências em entregáveis ou funcionalidades implementadas, desde que no escopo e **comprovadamente** por falha da Foursys. Atendimento prioritário em até **48 horas úteis**.
- **Sigilo e confidencialidade:** Regidos pelo **Acordo de Não Divulgação (NDA)** entre as partes, vigentes mesmo após o término do contrato, pelo prazo definido no NDA.
- **Propriedade intelectual:** Toda solução entregue (código, documentação) é de **propriedade exclusiva da Odontoprev** após o **pagamento integral**. A Foursys não possui direito autoral para uso em outros projetos; pode utilizar o conhecimento adquirido sem reproduzir o escopo desenvolvido para a Odontoprev.

---

## Seção 6 — Resumo de Investimento e Cronograma de Faturamento

**Posicionamento:** A Foursys vende **serviço** — entrega de valor (CoE + implantação e operação dos 5 aceleradores de IA, governança, capacitação, evidências) — e **não** alocação de pessoas por hora. O valor apresentado ao cliente é o **valor total do serviço** (preço de venda), composto por **(1) Serviço CoE** (time + parâmetros comerciais) e **(2) Pacote Serviços e Aceleradores de IA** (precificado em separado).

**Escopo precificado:** Apenas **CoE + implantação e operação dos aceleradores de IA**. SQAD existente **fora** do valor abaixo. Os valores são **diferentes por modelo** (Personalizado = mais recursos CoE; Conectado = CoE enxuto).

**Base de cálculo (referência interna):** Rate Card Foursys — perfis oficiais em `referencias/perfis-foursys-rate-card.csv`. A partir dessa base, aplicam-se os parâmetros comerciais abaixo para obter o **valor do serviço** ofertado ao cliente.

### Mapeamento CoE → Perfis Foursys (Rate Card)

| Papel no CoE | Perfil Foursys (Rate Card) | Senioridade | Preço/Hora (R$) | Usado em |
|--------------|---------------------------|-------------|-----------------|----------|
| Head de QA | Gerente de Projetos Sr / Tech Lead Sr | Sênior | 125,00 | **Só Personalizado** |
| TMO (Test Management Officer) | QA Leader TMO | Especialista | 155,00 | Personalizado e Conectado |
| QA Lead Sênior | Analista de Testes Automatizados (QA) Sr | Sênior | 95,00 | Personalizado e Conectado |

### Parâmetros comerciais (composição do valor do serviço)

O **valor do serviço** ofertado ao cliente incorpora os parâmetros abaixo. A base de cálculo (rate card × horas) representa a referência de custo direto; sobre ela aplica-se a estrutura comercial da Foursys para chegar ao preço de venda do **serviço**.

| Parâmetro | % |
|-----------|---|
| Impostos | 23,86% |
| Comissão | 1,80% |
| Liderança | 5,16% |
| MC (Margem de Contribuição) | 17,63% |
| **Total (encargos e margem)** | **48,45%** |

*Base de custo direto (rate card) = 51,55% do preço de venda. Logo: **Valor do serviço CoE = Base de cálculo ÷ 0,5155**.*

### Precificação dos Serviços e Aceleradores de IA

O valor total ofertado ao cliente inclui **dois componentes**: (1) **Serviço CoE** (governança, capacitação, operação do time) e (2) **Serviços e Pacote de Aceleradores de IA** (implantação, operação e uso dos 5 aceleradores: Analista Gherkin, DataForge, Agente Automatizador, QA4sysAccelerator, Dashboard de Visibilidade). Os aceleradores geram valor mensurável (ROI +10x, +6x, -95% setup, +70% cobertura, +80% visibilidade) e são precificados como parte do serviço.

| Componente | Personalizado (6 meses) | Conectado (6 meses) | Observação |
|------------|-------------------------|----------------------|------------|
| **Pacote Serviços e Aceleradores de IA** (5 aceleradores) | R$ 30.000/mês × 6 = **R$ 180.000** | R$ 26.000/mês × 6 = **R$ 156.000** | Implantação, operação, uso das IAs; Personalizado inclui maior suporte e governança sobre o pacote |
| **Valor mensal do pacote aceleradores** | R$ 30.000 | R$ 26.000 | |

*Valores do pacote aceleradores são referenciais; podem ser ajustados conforme política comercial (volume, prazo, primeiro contrato).*

### Investimento — Modelo Personalizado

Composição do time CoE: **Head 20% + TMO 50% + QA Lead 50%** (~1,2 FTE).

| Perfil | Dedicação | Horas/Mês | Preço/Hora | Valor/Mês |
|--------|-----------|-----------|------------|-----------|
| Gerente de Projetos Sr (Head) | 20% | 32 | R$ 125 | R$ 4.000 |
| QA Leader TMO | 50% | 80 | R$ 155 | R$ 12.400 |
| Analista de Testes Automatizados (QA) Sr (Lead) | 50% | 80 | R$ 95 | R$ 7.600 |
| **Total Personalizado** | | **192** | | **R$ 24.000/mês** |

- **Base de cálculo (6 meses):** 1.152 h × rate card → R$ 144.000  
- **Valor do serviço CoE (6 meses):** R$ 144.000 ÷ 0,5155 → **R$ 279.340**  
- **Pacote Serviços e Aceleradores de IA (6 meses):** R$ 180.000  
- **Valor total do serviço (6 meses):** R$ 279.340 + R$ 180.000 → **R$ 459.340** (valor ofertado ao cliente)  
- **Valor total do serviço/mês:** ~R$ 76.557

### Investimento — Modelo Conectado

Composição do time CoE: **TMO 50% + QA Lead 30%** (~0,8 FTE). Sem Head de QA.

| Perfil | Dedicação | Horas/Mês | Preço/Hora | Valor/Mês |
|--------|-----------|-----------|------------|-----------|
| QA Leader TMO | 50% | 80 | R$ 155 | R$ 12.400 |
| Analista de Testes Automatizados (QA) Sr (Lead) | 30% | 48 | R$ 95 | R$ 4.560 |
| **Total Conectado** | | **128** | | **R$ 16.960/mês** |

- **Base de cálculo (6 meses):** 768 h × rate card → R$ 101.760  
- **Valor do serviço CoE (6 meses):** R$ 101.760 ÷ 0,5155 → **R$ 197.402**  
- **Pacote Serviços e Aceleradores de IA (6 meses):** R$ 156.000  
- **Valor total do serviço (6 meses):** R$ 197.402 + R$ 156.000 → **R$ 353.402** (valor ofertado ao cliente)  
- **Valor total do serviço/mês:** ~R$ 58.900

### Cenário e Pontos Variáveis

| Variável | Impacto no Valor / Prazo |
|----------|--------------------------|
| Troca de perfil (ex.: TMO por Analista QA Esp R$ 86) | Reduz valor mensal |
| Inclusão do QA Lead opcional | Personalizado: +50% FTE; Conectado: +30% FTE |
| Duração do contrato (6 vs 12 meses) | Proporcional; 6 meses e o mínimo recomendado |
| Múltiplos ambientes ou treinamentos extras | Margem na faixa superior |

### Resumo de Valores — Valor Total do Serviço (preço ofertado ao cliente)

| Modelo | CoE (6 meses) | Pacote Aceleradores IA (6 meses) | **Valor total (6 meses)** | **Valor total/mês** | Faixa sugerida |
|--------|----------------|-----------------------------------|---------------------------|---------------------|----------------|
| **Personalizado** | R$ 279.340 | R$ 180.000 | **R$ 459.340** | ~R$ 76.557 | R$ 450.000 a R$ 470.000 |
| **Conectado** | R$ 197.402 | R$ 156.000 | **R$ 353.402** | ~R$ 58.900 | R$ 345.000 a R$ 360.000 |

*CoE = base de cálculo ÷ 0,5155. Valor total = CoE + Pacote Serviços e Aceleradores de IA. Faixa sugerida permite arredondamento comercial ou pequeno desconto.*

### Cronograma de Faturamento (Projeto Fechado)

Valores por parcela referem-se ao **valor total do serviço** (CoE + Pacote Aceleradores de IA).

| Parcela | % | Gatilho / Marco | Personalizado (R$ 459.340) | Conectado (R$ 353.402) |
|---------|---|----------------|----------------------------|------------------------|
| 1a Parcela | 20% | Start do Projeto (kick-off + assinatura) | R$ 91.868 | R$ 70.680 |
| 2a Parcela | 40% | Após o 1º mês de execução | R$ 183.736 | R$ 141.361 |
| 3a Parcela | 40% | Final da Homologação (entrega + aceite) | R$ 183.736 | R$ 141.361 |

**Condição de Pagamento:** 99 dias corridos a contar da emissão da NF-e no dia 1º de cada mês.

**Prazo total:** 6 meses (mínimo recomendado).

---

## Seção 7 — Matriz Comparativa e Próximos Passos

### Matriz Comparativa (Personalizado vs. Conectado)

*A SQAD Foursys (QAs) já existe e permanece sob contrato atual. A tabela refere-se ao **novo** escopo CoE + Aceleradores.*

| Critério | Modelo Personalizado | Modelo Conectado |
|----------|---------------------|-----------------|
| **Gestão Técnica** | Foursys (Head QA + TMO) | Foursys CoE (TMO) orienta |
| **Gestão Operacional** | Foursys pode assumir direção da operação com a SQAD | GP Odontoprev direciona a SQAD |
| **Aceleradores de IA (5)** | Todos habilitados | Todos habilitados |
| **Recursos NOVOS (CoE)** | ~1,2 FTE | ~0,8 FTE |
| **Esforço CoE (6 meses)** | ~1.152 h | ~768 h |
| **Valor total do serviço (6 meses)** | R$ 459.340 (faixa R$ 450k–470k) | R$ 353.402 (faixa R$ 345k–360k) |
| **Pontos fortes** | Governança forte, direção técnica Foursys, ROI máximo | Menor investimento, Odontoprev mantém controle operacional, mesmo pacote de aceleradores |
| **Pontos de atenção** | Maior investimento inicial | Requer GP cliente disponível para direcionar SQAD |
| **Ideal para** | Odontoprev quer delegar governança e direção técnica | Odontoprev quer aceleradores mantendo controle com seu GP |
| **ROI** | Máximo | Alto |

### Próximos Passos para o Executivo de Vendas

| # | Ação | Responsável | Prazo |
|---|------|------------|-------|
| 1 | Confirmar com Odontoprev: tamanho da SQAD atual, volumetria (US/sprint) e squads ativos | Executivo Foursys com Odontoprev | Esta semana |
| 2 | Obter Rate Card aprovado (R$/h) para composição do valor final da proposta CoE | Executivo Foursys (interno) | Esta semana |
| 3 | Validar modelo preferido (Personalizado x Conectado) com o decisor da Odontoprev | Executivo Foursys | Próxima reunião |
| 4 | Apresentar QA4sysAccelerator ao TI/Segurança da Odontoprev (local-first, zero cloud — aprovado em seguradoras) | Executivo Foursys com TI Odontoprev | Próxima reunião |
| 5 | Confirmar aprovação dos demais aceleradores (DataForge, Agente Automatizador) em Infra/Segurança | Executivo Foursys com TI Odontoprev | Próxima reunião |
| 6 | Emitir proposta comercial formal (CoE + Aceleradores) com valores em R$ e cronograma 20/40/40 | Foursys | Em até 3 dias úteis após validação |

---

*Proposta gerada pelo QA Manson | Studio QA Foursys | 02/03/2026*
*CONFIDENCIAL — Uso interno Foursys e cliente Odontoprev*
