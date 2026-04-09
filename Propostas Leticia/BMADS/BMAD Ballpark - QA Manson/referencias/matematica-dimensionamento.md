# Matemática de Dimensionamento — Studio QA Foursys
> Fonte de Verdade para o QA Manson | Use para calcular volumetria e faturamento

---

## Proporção Padrao Foursys

A proporção base para dimensionamento de entregaveis de QA e:

| User Stories (US) | Gherkins | Cenários Executados | Retestes |
|-------------------|----------|--------------------|---------| 
| **200 US** | **625** | **240** | **72** |
| 100 US | 312 | 120 | 36 |
| 50 US | 156 | 60 | 18 |
| 400 US | 1.250 | 480 | 144 |
| 500 US | 1.562 | 600 | 180 |
| 1.000 US | 3.125 | 1.200 | 360 |

**Formula de Proporção:**
- Gherkins = US x 3,125
- Cenários Executados = US x 1,2
- Retestes = US x 0,36

**Instrução:** Sempre ajuste proporcionalmente a partir da volumetria que o cliente informar.
Se o cliente não informar, estime com base no tipo de projeto e numero de jornadas criticas.

---

## Atividades-Chave e o que Entregar

| Atividade | Descricao | Responsavel |
|-----------|-----------|-------------|
| Validação de US | Analise e refinamento das User Stories antes do desenvolvimento | QA Lead / CoE |
| Desenho de Gherkins | Criação dos cenarios BDD (Given/When/Then) | QA Engineer + IA |
| Cenários Executados | Execução dos casos de teste (manual + automatizado) | QA Engineer |
| Retestes / Bugs | Re-execução apos correcao de defeitos | QA Engineer |
| Reports de QA | Relatorios de cobertura, defeitos e progresso por sprint | QA Lead / TMO |

---

## Modelos de Faturamento — Projetos Fechados

### Cronograma Padrao (3 Parcelas)

| Parcela | Percentual | Gatilho / Marco |
|---------|-----------|-----------------|
| 1a Parcela | 20% | Start do Projeto (assinatura + kick-off) |
| 2a Parcela | 40% | Após o 1º mês de execução |
| 3a Parcela | 40% | Final da Homologação (entrega e aceite) |

**Condição de Pagamento Padrao:** 99 dias corridos a contar da emissão da NF-e no dia 1º de cada mês.

### Exemplo Pratico

Valor Total do Projeto: R$ 100.000

| Parcela | Valor | Quando |
|---------|-------|--------|
| 1a | R$ 20.000 | Dia do Start |
| 2a | R$ 40.000 | Após 1º mês |
| 3a | R$ 40.000 | Final da Homologação |

---

## Dimensionamento de Squad por Modelo

### Modelo Personalizado / Conectado (com CoE)

| Papel | Dedicacao | Responsabilidade Principal |
|-------|-----------|---------------------------|
| Head de QA | Parcial | Estratégia, governança, relacionamento com cliente |
| TMO (Test Mgmt Officer) | Parcial/Total | Coordenacao tecnica, métricas, reportes |
| QA Lead | Total | Coordenacao de execução, revisao de Gherkins |
| QA Engineer Senior | Total | Automacao, scripts avançados, mentoria |
| QA Engineer Pleno | Total | Execução funcional + automação basica |
| QA Engineer Junior | Total | Execução manual, retestes, documentacao |

### Modelo Excelência (Staffing — sem CoE)

| Papel | Dedicacao | Responsabilidade Principal |
|-------|-----------|---------------------------|
| QA Engineer Senior | Total | Execução avancada sob direção do cliente |
| QA Engineer Pleno | Total | Execução funcional e automação basica |
| QA Engineer Junior | Total | Execução manual e retestes |

**NOTA:** No modelo Excelência, todos os papéis de Head, TMO e CoE sao do proprio cliente.

---

## Referência de Esforço por Acelerador

### Com Aceleradores (Modelos Personalizado e Conectado)

| Atividade | Esforço Manual (h) | Com Acelerador Foursys | Redução |
|-----------|-------------------|----------------------|---------|
| Gherkins (por jornada) | 8h manual (5 cenarios) | 2h IA (50 cenarios) | -75% tempo, +10x cobertura |
| Scripts de Automacao | 20 scripts/mês | 120 scripts/mês | +6x velocidade |
| Massa de Dados | 3-5 dias | 1 dia | +70% cobertura |

### Sem Aceleradores (Modelo Excelência)

| Atividade | Esforço Padrao Mercado |
|-----------|----------------------|
| Gherkins | 8h por jornada (5 cenarios) |
| Scripts de Automacao | 20 scripts/mês por QA Engineer |
| Massa de Dados | Processo manual do cliente |

---

## Cenario Especial: Cliente Ja Tem SQAD Foursys, Sem CoE

Quando o cliente **ja possui Squad Foursys (QAs alocados)** mas **não possui** contrato de CoE e **quer adquirir aceleradores e IA**:

| Item | Regra |
|------|-------|
| Escopo da proposta | Apenas **CoE + implantação e operacao dos 5 aceleradores**. NÃO incluir custo da SQAD existente. |
| Dimensionamento CoE Personalizado | Head 20% + TMO 50% + QA Lead 50% (opcional) ≈ 1,2 FTE → ~192 h/mes |
| Dimensionamento CoE Conectado | TMO 50% + QA Lead 30% (opcional) ≈ 0,8 FTE → ~128 h/mes |
| Duração recomendada | 6 meses (minimo para implantar aceleradores e adocao pela SQAD) |
| Precificação (6 meses) | Personalizado: ~1.152 h × Rate; Conectado: ~768 h × Rate. Faixas de referencia: Personalizado R$ 180k–220k, Conectado R$ 120k–150k (validar Rate Card). |
| Premissas obrigatorias na proposta | (1) SQAD existente confirmada; (2) ausencia de CoE; (3) interesse em aceleradores/IA; (4) aceleradores utilizados pela SQAD ja alocada. |

---

## Checklist de Informações Necessarias para Dimensionar

Antes de gerar uma proposta, colete ou estime:

- [ ] Cliente ja possui SQAD Foursys (QAs alocados)? Possui contrato de CoE? Interesse em adquirir aceleradores/IA?
- [ ] Número de User Stories (ou estimativa de jornadas criticas)
- [ ] Número de sistemas/aplicações envolvidas
- [ ] Existencia de automação atual (sim/nao + % cobertura)
- [ ] Rate Card (valor/hora ou budget disponivel)
- [ ] Modelo de contratacao desejado (Personalizado, Conectado ou Excelência)
- [ ] Prazo desejado e datas criticas (releases, auditorias, lancamentos)
- [ ] Nivel de maturidade atual de QA do cliente (basico/intermediario/avançado)

**Se qualquer item faltar:** Defina premissas lógicas, calcule e peça validação ao usuario.

---

*Referência para o QA Manson | Foursys Studio QA — 02/03/2026*
