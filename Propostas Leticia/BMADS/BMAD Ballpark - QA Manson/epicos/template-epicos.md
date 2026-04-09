# Template de Épicos - QA Manson
> Estimativa de Alto Nivel | Ballpark Framework - Passo 3

---

## Instruções de Uso

Este template serve como base para o Ballpark Agent gerar a tabela de épicos.
O agente ira preencher os valores de esforço com base no contexto fornecido em `inputs/contexto_negocio.md`.

**Legenda de Complexidade:**
- P (Pequeno): 1-2 semanas de esforço
- M (Médio): 2-4 semanas de esforço
- G (Grande): 1-2 meses de esforço
- GG (Muito Grande): 2+ meses de esforço

**Legenda de Perfis:**
- QAE: QA Engineer
- QAL: QA Lead / Senior
- DEV: Desenvolvedor (apoio)
- DO: DevOps / SRE
- PM: Project Manager / Scrum Master

---

## Tabela de Épicos

| # | Epico | Descrição | Complexidade | Perfis | Esforco Otimista (h) | Esforco Conservador (h) | Dependencias |
|---|-------|-----------|--------------|--------|---------------------|------------------------|-------------|
| EP01 | Diagnóstico de Maturidade QA | Avaliação do estado atual: processos, ferramentas, cobertura, pipelines e cultura de qualidade | M | QAL, PM | [h] | [h] | Acesso ao time e sistemas |
| EP02 | Estruturação de Processos e Padroes | Definição de estrategia de testes, criterios de aceite e governanca | M | QAL, QAE | [h] | [h] | EP01 |
| EP03 | Setup de Ambiente de Testes | Configuração de ambientes isolados, dados de massa de teste, acesso | G | QAE, DO | [h] | [h] | Acesso a infraestrutura |
| EP04 | Automacao - Camada API | Testes automatizados para APIs criticas (contrato, integração, regressao) | G | QAE, DEV | [h] | [h] | EP02, EP03 |
| EP05 | Automacao - Camada E2E | Testes end-to-end para fluxos criticos de negocio | GG | QAE, QAL | [h] | [h] | EP02, EP03 |
| EP06 | Integracao com Pipeline CI/CD | Testes automatizados integrados ao pipeline de entrega continua | G | QAE, DO | [h] | [h] | EP04, EP05 |
| EP07 | Testes de Performance (NFR) | Planejamento e execução de testes de carga e stress | G | QAE, DO | [h] | [h] | EP03 |
| EP08 | Métricas e Dashboards de Qualidade | KPIs de QA e dashboards de visibilidade para gestao | M | QAL, PM | [h] | [h] | EP06 |
| EP09 | Capacitação e Transferencia de Conhecimento | Workshops, documentação e treinamento para o time do cliente | M | QAL, PM | [h] | [h] | EP02 |
| EP10 | Sustentacao e Evolucao | Suporte, manutencao dos testes e evolucao da cobertura pós-implantação | [P/M/G] | QAE, QAL | [h/mes] | [h/mes] | Todos |

---

## Resumo por Fase

| Fase | Épicos | Prazo Estimado | Squad |
|------|--------|---------------|-------|
| Fase 0 - Diagnóstico | EP01 | 2-3 semanas | QAL, PM |
| Fase 1 - Fundacao | EP02, EP03 | 3-4 semanas | QAL, QAE, DO |
| Fase 2 - Automacao Core | EP04, EP05 | 6-10 semanas | QAE, QAL, DEV |
| Fase 3 - Integracao e NFR | EP06, EP07 | 4-6 semanas | QAE, DO |
| Fase 4 - Visibilidade e KT | EP08, EP09 | 2-3 semanas | QAL, PM |
| Fase 5 - Sustentacao | EP10 | Recorrente | QAE, QAL |

---

## Total Consolidado

| Cenario | Esforco Total (h) | Prazo Total | Squad Médio |
|---------|------------------|-------------|-------------|
| Otimista | [Somar horas] | [X semanas / Y meses] | [N pessoas] |
| Conservador | [Somar horas] | [X semanas / Y meses] | [N pessoas] |

---

## Premissas da Estimativa

1. O cliente disponibiliza ambiente de teste funcional ate o inicio da Fase 1
2. O time do cliente (ao menos 1 tech lead) disponivel para alinhamentos semanais
3. Acesso ao repositório de codigo e documentação tecnica desde o inicio
4. Uso de ferramentas open source e permitido
5. Testes de performance cobrem apenas os 5 fluxos mais criticos
6. Sustentacao (EP10) e opcional via contrato de suporte separado

---

Gerado em: 02/03/2026 | Ballpark Agent - QA Manson
