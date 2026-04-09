# Ata de Reunião
## Testes de Carga k6 — Definição de Abordagem e Ferramental · Projeto Zurich

**Data:** 06 de Abril de 2026
**Plataforma:** Microsoft Teams
**Registrado por:** Foursys — Studio QA | Pré-Vendas

---

## Participantes

### Zurich Insurance Group
- Adrian Kalczuk
- Henrique Santos

### Foursys
- Letícia de Oliveira
- Rodrigo Pedrosa

---

## Objetivo da Reunião

Detalhar a abordagem técnica para o piloto de testes de carga, definir a ferramenta a ser utilizada, alinhar a estratégia de observabilidade e confirmar o sistema-alvo da PoC.

---

## 1. Foco e Escopo dos Testes

A Zurich sinalizou que o foco da PoC de carga é predominantemente no **back-end** — APIs e serviços — e não em interface de usuário ou front-end.

O contexto mencionado foi o da **tríade de testes**: a intenção é construir uma base sólida de testes em camadas, sendo os testes de carga parte da estratégia maior de qualidade.

O sistema indicado como **primeiro piloto de testes de carga** é o **SEM (open manager)** — solução que a Zurich está desenvolvendo dentro da nova arquitetura baseada em ATIs, que gera arquivos a partir de JSON. Esta será a primeira execução estruturada de carga sobre esse sistema.

> **Nota:** O SEM foi indicado pelo cliente como candidato ao piloto por ser a iniciativa mais atual no contexto da migração ATI. Os sistemas TIA e Sinistros poderão ser abordados em fase posterior.

---

## 2. Definição da Ferramenta — k6 vs. NBomber

Foram avaliadas duas ferramentas durante a reunião:

| Ferramenta | Observações |
|---|---|
| **k6** | Open source, já homologado no catálogo interno Zurich, integração nativa com Azure DevOps, scripts em JavaScript, sem custo de licença, com capacidade de evolução |
| **NBomber** | Alternativa que roda sobre xunit e nunit (ecossistema .NET); possui custos de licenciamento |

**Decisão:** O **k6 foi mantido como ferramenta-alvo da PoC**. A homologação interna e a ausência de custos de licença foram fatores determinantes. O NBomber foi descartado para esta fase.

Foi levantada a questão sobre a necessidade de xunit/nunit para a execução dos testes: **se o k6 se conectar diretamente ao Azure DevOps, o uso de xunit/nunit não é necessário** — os scripts k6 em JavaScript substituem esse papel dentro da pipeline.

---

## 3. Estratégia de Integração com o Azure DevOps

A Zurich deseja uma solução integrada à esteira existente, não apenas execução isolada da ferramenta. A abordagem ficou definida em duas fases:

**Fase 1 — Execução Isolada:**
Instalação do k6 na VM e execução manual dos scripts via SSH, com coleta de resultados e validação dos cenários.

**Fase 2 — Integração com a Pipeline:**
Incorporação do k6 à esteira Azure DevOps por meio de um arquivo YAML que define os componentes utilizados e a forma de chamada do k6. Os scripts precisam estar **versionados no repositório Azure DevOps**.

Estrutura esperada do YAML: definição do stage, referência aos scripts k6, variáveis de ambiente e publicação dos artefatos de resultado com quality gate configurado.

---

## 4. Observabilidade — Métricas de Aplicação (não apenas de Infraestrutura)

O cliente reforçou que o interesse não é apenas nas métricas de infraestrutura (CPU, memória da VM), mas nas **métricas de performance da aplicação** — latência, throughput, taxa de erro do ponto de vista do consumidor da API.

**Ferramentas de observabilidade já utilizadas pela Zurich:**

| Ferramenta | Papel |
|---|---|
| **ELK com Kibana** | Análise de logs de aplicação durante as execuções de carga |
| **Dynatrace** | Principal ferramenta de APM — rastreamento de transações por camada (aplicação, banco, integrações) |
| **Grafana** | Mencionado como opção complementar de visualização |

**Alinhamento importante:** A Foursys deixou claro que o monitoramento da aplicação é responsabilidade do time da Zurich durante os testes — as ferramentas (Dynatrace, ELK) já existem no ambiente. A Foursys orientará o time sobre o que observar e como correlacionar os dados com as métricas do k6.

O cliente perguntou se é possível **coletar os dados de performance do Dynatrace e ELK e centralizá-los em um dashboard**. A Foursys confirmou que isso é tecnicamente viável e pode ser avaliado como evolução — não está no escopo da PoC, mas é um próximo passo natural.

---

## 5. Encaminhamentos

| # | Ação | Responsável | Prazo |
|---|---|---|---|
| 1 | Confirmar disponibilidade da VM e permissão de instalação de software | Adrian Kalczuk | 09/04 |
| 2 | Confirmar conectividade entre a VM e os endpoints do SEM no ambiente de homologação | Adrian Kalczuk | 09/04 |
| 3 | Disponibilizar credenciais e confirmar o tipo de autenticação das APIs do SEM | Adrian Kalczuk | 09/04 |
| 4 | Confirmar instrumentação do Dynatrace e ELK no ambiente de homologação | Adrian Kalczuk | 09/04 |
| 5 | Disponibilizar repositório no Azure DevOps para versionamento dos scripts k6 | DevOps Zurich | 09/04 |
| 6 | Agendar sessão de Discovery com ponto focal técnico (mínimo 1 hora) | Henrique Santos | 09/04 |
| 7 | Atualizar proposta formal com sistema-piloto SEM e enviar SoW | Foursys (Letícia / Rodrigo) | 09/04 |

---

## Observações Gerais

- O **SEM (open manager)** substitui Motor TIA e Sinistros como sistema-alvo da PoC — este será o primeiro teste de carga estruturado sobre o sistema.
- A estrutura que será montada (scripts k6 versionados + pipeline integrada) é **reutilizável**: após a PoC, o time Zurich poderá replicar o modelo para outros sistemas apenas criando novos scripts com os endpoints desejados.
- A Foursys reforçou que o **NBomber foi descartado** para esta fase em razão dos custos de licenciamento e da homologação prévia do k6 no catálogo Zurich.
- O Grafana foi mencionado como possibilidade de observabilidade visual complementar — a ser avaliado conforme evolução do projeto.

---

> *Documento gerado com base nas notas de reunião fornecidas pela equipe Foursys.*
> *Foursys Studio QA — 06/04/2026*
