# Proposta 2 — PoC k6 · Testes de Carga e Performance
**Cliente:** Zurich Insurance Group · **Elaborado por:** Foursys Studio QA
**Data:** 07/04/2026 · **Versão:** 8.0 · **Válida por:** 15 dias corridos
**Referência:** Reuniões 27/03, 01/04 e 07/04/2026 · k6 homologado no catálogo Zurich

---

## 1. Estrutura da Solução

![Arquitetura da Solução — PoC k6](../../../.cursor/projects/c-Users-Let-ciaAparecidaGon-Desktop-Propostas-Leticia/assets/zurich-k6-arquitetura-solucao-v3.png)

O k6 entra na esteira existente como um novo **stage de performance** — sem substituir nenhuma ferramenta atual.

**Pipeline sequencial:**
```
Build  →  SonarQube (quality gate de código)  →  k6 (quality gate de performance)
```

- Se o SonarQube reprovar → o k6 **não executa**
- Se o k6 reprovar (p95 acima do threshold, taxa de erro alta) → **pipeline falha e bloqueia o deploy**
- Os secrets vêm do Azure Key Vault — nunca ficam no código

| Componente | Função |
|---|---|
| Azure DevOps Pipeline | Orquestra os stages — dispara o k6 automaticamente ou sob demanda |
| Runner / VM 1 | Self-hosted agent — compartilhado com o Selenium Grid (Proposta 1) |
| VM k6 Executor / VM 4 | VM dedicada onde o k6 é instalado e gera a carga |
| Azure Key Vault | Armazena credenciais — nunca no código |
| Aplicação Piloto (back-end) | Alvo dos testes — acessada via VNet privada |
| Dynatrace + ELK + Azure Monitor | Observabilidade — ferramentas já em uso pela Zurich |

> O k6 gera tráfego de fora para dentro, via VNet privada. **Nada é instalado na aplicação-alvo.**

**Fluxo de rede:**
```
VM k6 Executor  →  VNet / Subnet  →  NSG (regras de acesso)  →  Aplicação Piloto (APIs)
```

**Modos de execução disponíveis:**

| Modo | Como dispara | Quando usar |
|---|---|---|
| Automático | Push / merge na branch configurada | Regressão contínua, quality gate |
| Manual | Run Pipeline no portal Azure DevOps | Validação antes de release |
| Agendado | Cron trigger na pipeline | Baseline periódico de performance |

---

## 2. Escopo — Frente de Testes de Carga

### Cobertura dos Testes

| Área | O que será coberto |
|---|---|
| **APIs** | Endpoints definidos no Discovery — comportamento sob carga simultânea |
| **Tipos de teste** | Carga (load) e estresse (stress) |
| **Perfil de carga** | Simulação de usuários virtuais com ramp-up e carga progressiva |
| **Validação** | Execução em múltiplas rodadas para estabilização e confirmação dos resultados |

### Implementação

- Criação e organização da estrutura do projeto de testes no repositório
- Desenvolvimento de scripts com parametrização de dados
- Definição de variáveis de ambiente e padrões de execução
- Validação inicial dos scripts e estabilização em ambiente de homologação

### Execução e Ambiente

- Apoio na configuração e execução do k6 na VM Executor
- Validação de acesso às APIs e ao ambiente de execução
- Ajustes de execução conforme restrições e comportamento do ambiente
- Suporte na integração com a pipeline, se aplicável

### Análise e Resultados

- Validação de tempo de resposta e taxa de erro por endpoint
- Análise de estabilidade e comportamento do sistema sob carga
- Avaliação da capacidade suportada pela aplicação
- Monitoramento de recursos de infraestrutura durante a execução
- Identificação de gargalos por camada
- Definição do limite de capacidade com base nos dados coletados

---

## 3. Configuração e Montagem dos Testes

**DevOps** configura o ambiente; **QA** instala o k6 e entrega os testes rodando.

### O que o DevOps faz
- Configura o self-hosted agent pool no Azure DevOps (Runner — VM 1)
- Integra o Azure Key Vault à pipeline para fornecimento seguro de credenciais
- Entrega o YAML do stage `PerformanceTest` completo e pronto para incorporação
- Configura o Storage Account para armazenamento dos resultados
- Valida a integração de ponta a ponta: pipeline dispara → k6 executa → artefato publicado

### O que o QA faz
- Conduz o Discovery com o time técnico da Zurich (endpoints, autenticação, thresholds)
- Instala e configura o k6 na VM Executor (VM 4)
- Valida conectividade: VM Executor → APIs da Aplicação Piloto
- Implementa os scripts de teste em JavaScript com autenticação dinâmica e stages de carga graduais
- Executa manualmente via SSH e valida os resultados
- Apoia e solicita configurações ao DevOps para rodar o k6 na VM

### YAML do stage k6 (entregue pela Foursys)

```yaml
- stage: PerformanceTest
  dependsOn: QualityGate
  condition: succeeded()
  jobs:
    - job: RunK6
      pool: 'SelfHostedPool-QA'
      steps:
        - task: AzureKeyVault@2
          inputs:
            azureSubscription: 'zurich-sub'
            KeyVaultName: 'kv-qa-zurich'
            SecretsFilter: 'api-token,api-url'
        - script: |
            k6 run scripts/load-test.js \
              --env API_URL=$(api-url) \
              --env API_TOKEN=$(api-token) \
              --out json=results/output.json
          displayName: 'Executar k6 — Aplicação Piloto'
        - task: PublishBuildArtifacts@1
          inputs:
            PathtoPublish: 'results/'
            ArtifactName: 'k6-results'
```

### Entregáveis

| # | Entregável | Semana |
|---|---|---|
| E1 | Entendimento documentado da aplicação e dos fluxos críticos | Semana 1–2 |
| E2 | Definição de resultados esperados e quality gates de performance | Semana 1–2 |
| E3 | Scripts de teste de carga implementados no k6 (cenários principais) | Semana 3–4 |
| E4 | Execução validada manualmente na VM (via SSH) | Semana 3 |
| E5 | Execução validada de forma automatizada na pipeline (integração com DevOps) | Semana 4 |
| E6 | Evidências de execução e resultados coletados (logs, métricas, prints) | Semana 4–5 |

---

## 4. Valor e Tempo

### Relação com a Proposta 1 — Selenium Grid

A Proposta 2 inicia na **Semana 3 da Proposta 1**, quando o Runner (VM 1) já está configurado. A infraestrutura é compartilhada — sem necessidade de nova VM para o agente.

```
Proposta 1 — Selenium Grid
├── Semana 1–2 · Kickoff / Discovery
├── Semana 3   · Fundação ──────────────────────── ← início da Proposta 2
├── Semana 4   · Integração e Validação
└── Semana 5   · Handover assistido

Proposta 2 — k6 Performance
               ├── Semana 1–2 · Kickoff / Discovery k6
               ├── Semana 3   · Setup Infra + k6
               ├── Semana 4   · Integração + Monitoramento + Testes
               └── Semana 5   · Handover
```

### Investimento

| Cenário | Semanas | Horas | Valor estimado |
|---|---|---|---|
| Otimista | 5 | ~115h | R$ 24.600 |
| Conservador | 5–6 | ~160h | R$ 33.800 |

> Valor confirmado após a etapa de Discovery. Variação de ±15%.
> Rates: Especialista QA R$ 125/h · DevOps/SRE R$ 125/h · Lead TMO R$ 155/h · Fator: 0,5155.

### Cronograma

| Semana | Fase | Entregas |
|---|---|---|
| Semana 1–2 | Kickoff + Discovery | E1 · E2 |
| Semana 3 | Setup Infra + k6 | E3 · E4 |
| Semana 4 | Integração + Testes | E5 · E6 (parcial) |
| Semana 5 | Handover + Aceite | E6 (completo) · Aceite formal |

### Faturamento

| Parcela | % | Gatilho |
|---|---|---|
| 1ª | 30% | Assinatura do contrato |
| 2ª | 30% | Aceite dos scripts com métricas validadas (Semana 3) |
| 3ª | 40% | Aceite final — evidências + pipeline integrada (Semana 5) |

> Condição: 99 dias a partir da NF-e emitida no dia 1º do mês.

---

### Premissas bloqueantes (antes do kickoff)

| # | Premissa |
|---|---|
| P1 | Acesso à VM Executor (VM 4) com permissão de instalação |
| P2 | Credenciais de autenticação das APIs de homologação |
| P3 | Conectividade confirmada: VM Executor → APIs da Aplicação Piloto (via VNet/NSG) |
| P4 | Repositório Azure DevOps disponível para versionamento dos scripts |

---

*Foursys Studio QA · Letícia de Oliveira · Rodrigo Pedrosa · Versão 8.0 · 07/04/2026*
