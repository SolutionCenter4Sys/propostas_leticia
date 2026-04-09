# Proposta 1 — Pavimentação da Plataforma de QA + Quality Gateway
## Selenium Grid 4 · Azure DevOps · SonarQube

**Cliente:** Zurich Insurance Group
**Elaborado por:** Foursys — Studio QA | Pré-Vendas
**Data:** 06 de Abril de 2026
**Versão:** 2.0 — Revisada pós-reunião 01/04/2026
**Validade:** 15 dias corridos

---

## Posicionamento

> **A Foursys não executa os testes. A Foursys estrutura a plataforma, define o padrão e capacita as squads Zurich para operar com autonomia.**

O cliente possui infraestrutura existente (VMs, Azure DevOps, Selenium em execução descentralizada) e SonarQube em implantação. O papel da Foursys é de consultoria técnica: centralizar, padronizar, integrar e transferir o conhecimento. A operação contínua fica com o time Zurich.

---

## Contexto

A Zurich está em um momento de amadurecimento do estágio de QA. A automação com Selenium existe, mas está dispersa entre squads sem padrão. O pipeline Azure DevOps é maduro, porém o QA ainda não funciona como um **Gateway de Qualidade** real dentro do fluxo de entrega.

Dois desafios centrais:

- **Descentralização:** cada squad tem seu próprio jeito de rodar Selenium — sem Grid centralizado, sem padrão de script, sem visibilidade unificada
- **Ausência de Quality Gate:** o SonarQube está em implantação, mas ainda não há critérios definidos de bloqueio de entrega com base em qualidade

A volumetria de sistemas é expressiva (+60 sistemas). O objetivo desta proposta é criar a **base padronizada** que todas as squads vão usar — não automatizar tudo agora.

---

## A Solução Foursys

### Selenium Grid 4 — Centralização e Padronização

A Foursys estrutura o Selenium Grid centralizado nas VMs existentes da Zurich e define o padrão que todas as squads vão seguir.

**O que entra:**
- Instalação e configuração do **Selenium Grid 4** (Hub + Nodes) nas VMs Zurich
- Integração com **Azure DevOps** — pipeline YAML com trigger automático em PRs
- Integração com **SonarQube** — Quality Gate com thresholds definidos
- **Template de script padronizado** (Page Object Model em C#/.NET) para as squads
- **1 projeto piloto** de automação (Motor TIA ou Sinistros) para validar o padrão
- Capacitação do time Zurich para replicar em outros sistemas

**O que fica para uma próxima fase:**
- Automação de todos os sistemas (+60)
- Sustentação contínua dos scripts
- Expansão do Quality Gate para cobertura total

---

## Fluxo por Semana

### Semana 1 — Discovery e Planejamento

**Objetivo:** Entender o ambiente atual e definir a arquitetura da plataforma.

**Atividades:**
- Kickoff com time técnico Zurich (Adrian, Henrique, Natalia)
- Levantamento da configuração atual das VMs (SO, recursos, rede)
- Mapeamento das squads e como cada uma usa o Selenium hoje
- Validação do status do SonarQube (versão, integração atual)
- Definição dos critérios do Quality Gate (thresholds de cobertura, duplicidade, bugs)
- Confirmação do sistema piloto para validação do padrão (TIA ou Sinistros)
- Validação de acessos: repositório Azure DevOps, VMs, SonarQube

**Entregas:**
- Arquitetura da plataforma aprovada
- Critérios do Quality Gate definidos
- Acessos validados

---

### Semana 2 — Setup do Selenium Grid

**Objetivo:** Grid centralizado no ar e integrado ao Azure DevOps.

**Atividades:**
- Instalação e configuração do Selenium Grid 4 (Hub + Nodes) nas VMs
- Configuração de execução paralela e multi-browser
- Pipeline YAML no Azure DevOps configurado com trigger em PRs
- Smoke test do pipeline (execução mínima validando Hub → Node → DevOps)
- Integração do SonarQube na pipeline
- Validação end-to-end: PR criado → pipeline dispara → Grid executa → SonarQube analisa

**Entregas:**
- Selenium Grid 4 funcionando
- Pipeline Azure DevOps integrado
- SonarQube conectado à esteira

---

### Semana 3 — Quality Gate + Template de Script

**Objetivo:** Quality Gate ativo e template de script validado com projeto piloto.

**Atividades:**
- Configuração dos thresholds do Quality Gate no SonarQube
- Desenvolvimento do template de script (Page Object Model em C#/.NET)
- Criação do projeto piloto no sistema escolhido (TIA ou Sinistros)
- Validação do template com pelo menos 1 fluxo crítico automatizado
- Execução do piloto passando pelo Grid → DevOps → SonarQube → Quality Gate
- Documentação do padrão para replicação por outras squads

**Entregas:**
- Quality Gate ativo e bloqueando entregas fora do padrão
- Template de script validado e documentado
- Projeto piloto aprovado

---

### Semana 4 — Capacitação e Handover

**Objetivo:** Time Zurich capacitado para replicar o padrão em outros sistemas.

**Atividades:**
- Workshop prático (2–3h) com time Zurich:
  - Como configurar um novo projeto no Grid
  - Como usar o template de script
  - Como interpretar os resultados do Quality Gate
  - Como expandir para um novo sistema
- Entrega da documentação técnica completa
- Entrega do runbook de operação
- Aceite formal da Zurich

**Entregas:**
- Time capacitado
- Documentação e runbook entregues
- Aceite formal

---

## Os 7 Entregáveis

| # | Entregável | Semana |
|---|---|---|
| E1 | Arquitetura da plataforma aprovada | 1 |
| E2 | Selenium Grid 4 instalado e funcionando | 2 |
| E3 | Pipeline Azure DevOps integrado ao Grid | 2 |
| E4 | SonarQube conectado à esteira | 2 |
| E5 | Quality Gate ativo com thresholds definidos | 3 |
| E6 | Template de script padronizado (POM C#/.NET) | 3 |
| E7 | Workshop + documentação + runbook | 4 |

---

## Premissas

| # | Premissa | Dependência | Impacto |
|---|---|---|---|
| P1 | VMs disponíveis com recursos suficientes para Hub + Nodes | Antes do kickoff | 🔴 Bloqueante total |
| P2 | Credenciais e acessos liberados (VMs, DevOps, SonarQube) | Antes do kickoff | 🔴 Bloqueante total |
| P3 | SonarQube instalado e acessível | Antes do kickoff | 🔴 Bloqueante total |
| P4 | Sistema piloto definido e ambiente de homologação disponível | Até fim da S1 | 🟠 Bloqueante de fase |
| P5 | Critérios do Quality Gate validados pelo time Zurich | Até fim da S1 | 🟠 Bloqueante de fase |
| P6 | Pelo menos 1 fluxo crítico documentado do sistema piloto | Até início da S3 | 🟡 Risco de retrabalho |
| P7 | Aceite do Quality Gate e template em até 2 dias úteis | Durante o projeto | 🟡 Risco de retrabalho |
| P8 | Mínimo 3 pessoas do time QA confirmadas para workshop | Antes da S4 | 🟢 Entrega incompleta |

> *O cronograma de 4 semanas é viável desde que as premissas acima estejam atendidas. O não atendimento desloca o prazo proporcionalmente, sem custo adicional para a Zurich.*

---

## O que a Zurich assume após o Handover

- Replicação do padrão para os outros sistemas (+60) usando o template entregue
- Manutenção e evolução dos scripts com o time interno
- Expansão do Quality Gate para novas squads
- Sustentação da plataforma e do Grid

---

## Time e Esforço

| Perfil | Dedicação | Horas |
|---|---|---|
| QA Lead / Especialista Grid | Full time | 80–100h |
| Engenheiro DevOps | Full time | 60–80h |
| QA Lead / Coordenação (TMO) | Part time | 20–30h |
| **Total** | | **~160–210h** |

---

## Resumo de Investimento

| Cenário | Horas | Prazo | Investimento |
|---|---|---|---|
| Otimista | ~160h | 4 semanas | R$ 33.800 |
| Conservador | ~210h | 4–5 semanas | R$ 44.400 |

> Estimativa Ballpark ±15%. Valores confirmados após Discovery (06/04/2026).
> Rates: QA Lead R$125/h · DevOps R$104/h · TMO R$155/h ÷ fator 0.5155.

### Cronograma de Faturamento sugerido
- **30%** no kickoff
- **40%** na entrega do Grid + Quality Gate (Semana 3)
- **30%** no aceite final do workshop e documentação

---

## Macro Cronograma

| Semana | Foco | Entrega Principal |
|---|---|---|
| Semana 1 | Discovery e Planejamento | Arquitetura aprovada |
| Semana 2 | Setup Grid + Pipeline + SonarQube | Grid no ar · DevOps integrado |
| Semana 3 | Quality Gate + Template + Piloto | Quality Gate ativo · Template validado |
| Semana 4 | Workshop + Handover | Time capacitado · Projeto encerrado |

**Duração total: 4 semanas**

---

## Próximos Passos

| # | Ação | Responsável | Prazo |
|---|---|---|---|
| 1 | Confirmar disponibilidade das VMs para Hub e Nodes | Adrian Kalczuk | 06/04 |
| 2 | Confirmar status do SonarQube (versão e acesso) | Adrian Kalczuk | 06/04 |
| 3 | Definir sistema piloto (TIA ou Sinistros) | Henrique / Natalia | 06/04 |
| 4 | Confirmar critérios iniciais do Quality Gate | Henrique / Natalia | 06/04 |
| 5 | Validação interna da proposta pela equipe Foursys | Letícia / Rodrigo | 06/04 |
| 6 | Envio da proposta formal com SoW | Foursys | até 08/04 |

---

> **Foursys Studio QA** | Elaborado por Ballpark Agent — BMAD-QA Foursys
> Proposta revisada com base na reunião de 01/04/2026.
> Plataforma: Selenium Grid 4 · Azure DevOps · SonarQube | Duração: 4 semanas
