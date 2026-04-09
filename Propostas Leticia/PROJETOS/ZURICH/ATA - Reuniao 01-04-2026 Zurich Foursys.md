# Ata de Reunião
## Estruturação de QA & Testes de Carga — Projeto Zurich

**Data:** 01 de Abril de 2026 — 15h00
**Plataforma:** Microsoft Teams
**Registrado por:** Foursys — Studio QA | Pré-Vendas

---

## Participantes

### Zurich Insurance Group
- Adrian Kalczuk
- Henrique Santos *(Ponto de Contato Principal — comunicação formal via e-mail)*
- Natalia Marques
- Raphaela Marques
- Gabriel Casasco

### Foursys
- Rodrigo Pedrosa
- Marcos Marcelino
- Fabiana Custódio
- João Voss
- Alessandro Lyra
- Letícia de Oliveira
- Gustavo de Queiroz

---

## Objetivo da Reunião

Definir a estratégia de pavimentação da plataforma de testes, padronização de processos e critérios para o piloto de carga e escalabilidade.

**Stakeholders:** Foursys & Zurich
**Ponto de Contato Principal:** Henrique Santos — comunicação e encaminhamentos formais via e-mail.

---

## 1. Cenário Atual e Contexto Tecnológico

**Infraestrutura:**
A Zurich utiliza atualmente VMs (Máquinas Virtuais) para execução do Selenium. O AKS (Azure Kubernetes Service) não está em uso no momento.

**Pipeline:**
O ecossistema Azure DevOps possui uma esteira de CI/CD madura, porém o processo de deploy ainda ocorre de forma híbrida — parte manual, parte automatizada.

**Desafio principal:**
Necessidade de amadurecer o estágio de QA, transformando-o em um **"Gateway de Qualidade"** funcional dentro do fluxo de entrega. O QA hoje não bloqueia entregas de baixa qualidade.

---

## 2. Objetivos da Solução — Escopo Foursys (Proposta 1)

O foco da entrega é a **pavimentação da plataforma**, garantindo que as squads tenham autonomia sob um modelo padronizado:

**Centralização:**
Simplificar o desenho e centralizar o Selenium Grid. Hoje cada squad opera de forma isolada, sem padrão comum.

**Integração Total:**
Garantir conectividade fluida entre a plataforma de testes, Azure DevOps e SonarQube. O SonarQube está em processo de implantação pela equipe Zurich.

**Governança:**
Definir ferramentas, metodologias e modelos de scripts que sirvam de padrão para todas as equipes internas. O objetivo é que as squads operem com autonomia após a Foursys estruturar a base.

---

## 3. Estratégia de Testes de Carga e Escalabilidade (Proposta 2)

A Zurich busca padronizar o processo de testes de carga na mesma plataforma e ambiente existentes. O piloto focará em:

**Validação em VM:**
Realizar testes iniciais em VM para validar o comportamento das aplicações e, a partir daí, projetar a escala futura. Não há necessidade de nova infraestrutura neste momento.

**Dimensionamento e Capacity:**
Realizar uma POC para entender a volumetria — atualmente desconhecida. O objetivo é definir quantos testes podem ocorrer simultaneamente e qual o comportamento dos sistemas sob carga.

**Métricas de Escala:**
Criar uma **"Estrutura Mínima"** replicável por squad. O modelo deve começar com métricas de escalabilidade baixas para permitir medição precisa do crescimento e necessidade de hardware e recursos.

**Definição de Ferramental:**
A Zurich estava avaliando k6 e JMeter. Objetivo é escolher a ferramenta ideal e definir como as integrações e a infraestrutura serão preparadas para suportar os testes de carga.

> **Nota Foursys:** O k6 foi identificado como a ferramenta mais aderente ao contexto (integração nativa com Azure DevOps e Monitor, open source, leve nas VMs). Será confirmado se está homologado no ambiente Zurich antes do kickoff.

---

## 4. Inovação e Visão de Futuro

A evolução da base de testes contemplará o uso de tecnologias emergentes para ganho de eficiência:

**IA e Gherkin:**
Utilizar Inteligência Artificial para geração automática de arquivos Gherkin integrados ao Azure DevOps.

**Dicionário de Massa (Taxonomia):**
Criação de um dicionário de massa de dados para testes, garantindo organização e reutilização de cenários entre squads e sistemas.

**Evolução do Selenium:**
Enriquecer a base atual de automação para suportar novas demandas com inteligência — scripts mais resilientes, menos manutenção.

---

## 5. Próximos Passos e Business Case

**Business Case:**
A conclusão das POCs (Proposta 1 e Proposta 2) fornecerá os insumos técnicos e financeiros para a aprovação do Business Case final da Zurich, incluindo:

- Viabilidade técnica dos serviços propostos
- Definição de custos de montagem e sustentação
- Métricas reais de ganho de performance e segurança através do Gateway de Qualidade

**Alinhamento contínuo:**
Toda a comunicação e encaminhamentos formais serão realizados via e-mail com **Henrique Santos** e **Adrian Kalczuk**.

**Prazo de entrega das propostas revisadas:**
A Foursys se comprometeu a apresentar uma nova visão de cada solução até **segunda-feira, 06/04/2026**, com interações com o time Zurich no meio tempo conforme necessário.

---

## Encaminhamentos

| # | Ação | Responsável | Prazo |
|---|---|---|---|
| 1 | Confirmar se k6 está homologado no ambiente Zurich | Adrian Kalczuk | 06/04 |
| 2 | Confirmar disponibilidade do ambiente de homologação e VMs | Adrian Kalczuk | 06/04 |
| 3 | Confirmar fluxos prioritários de TIA e Sinistros | Henrique / Natalia | 06/04 |
| 4 | Confirmar status do SonarQube (versão e integração) | Adrian Kalczuk | 06/04 |
| 5 | Confirmar disponibilidade de massa de dados para os pilotos | Time técnico Zurich | 06/04 |
| 6 | Revisão das propostas 1 e 2 com novo posicionamento | Foursys (Letícia / Rodrigo) | 06/04 |
| 7 | Envio das propostas formais com SoW | Foursys | até 08/04 |

---

## Observações Gerais

- A Foursys reforçou que o papel neste engajamento é de **consultoria e estruturação** — não de execução contínua. O objetivo é capacitar o time Zurich para operar com autonomia após o handover.
- O cliente sinalizou que as POCs desta fase subsidiarão a decisão de contratação de serviços maiores (Business Case). A Foursys deve garantir que os entregáveis gerem dados mensuráveis e claros para essa decisão.
- Comunicação posterior à reunião: exclusivamente via e-mail com Henrique e Adrian.

---

> *Documento gerado com base nas notas de reunião fornecidas pela equipe Foursys.*
> *Foursys Studio QA — 01/04/2026*
