# Aceleradores Foursys — Studio QA
> Fonte de Verdade para o QA Manson | Argumentos Obrigatórios em Toda Proposta

---

## Visão Geral

Os Aceleradores Foursys sao componentes exclusivos da **Torre de Excelência (CoE)**.
Eles so estao disponíveis nos modelos **Personalizado** e **Conectado**.
O modelo **Excelência (Staffing)** NÃO pode prometer ganhos destes aceleradores.

---

## 01 | Pipeline Shift-Left

**O que é:** Metodologia de atuação preventiva em QA, cobrindo todo o ciclo de vida do projeto.

**Cobertura:**
- **Upstream:** Assessment, Planejamento e Qualidade de Requisitos
- **Downstream:** Design, Execução, Homologação e Certificação

**Ganho:** Prevenção de defeitos antes do desenvolvimento, reduzindo drasticamente o custo de retrabalho.

**Argumento Comercial:** Atuamos desde o nascimento das User Stories, nao apenas no final. Isso significa detectar bugs quando custam centavos — nao milhares.

---

## 02 | Engenharia de Gherkin com IA — "Analista Gherkin" + "O Entrevistador"

**O que é:** Ferramentas de IA que elevam a cobertura de cenários de teste via geração automatizada de Gherkins.

| Metodo | Cenarios por Jornada |
|--------|---------------------|
| QA Manual (mercado) | 5 cenários |
| Foursys com IA | 50 cenários |
| **Ganho** | **+10x de prevencao de falhas críticas** |

**Como funciona:**
- "O Entrevistador" extrai requisitos e regras de negócio do cliente de forma estruturada
- "Analista Gherkin" transforma os requisitos em Gherkins no padrao BDD (Given/When/Then)

**Restrição:** Exclusivo dos modelos Personalizado e Conectado (requer estrutura de CoE).

**Argumento Comercial:** "Enquanto o mercado cobre 5 jornadas críticas por sprint, nosso Analista Gherkin cobre 50 — garantindo 10x mais prevencao de falhas antes de chegar em produção."

---

## 03 | Massa de Dados Sintetica — DataForge

**O que é:** Gerador automatizado de massa de dados integrada para testes, sem vicio de dados e sem dependencia manual.

| Metodo | Tempo para Massa de Dados |
|--------|--------------------------|
| Processo Manual | Dias ou semanas de espera |
| DataForge | 1 dia |
| **Ganho** | **+70% de cobertura funcional garantida** |

**Problema que resolve:** Um dos principais gargalos de QA e aguardar massa de dados para testar. O DataForge elimina esse bloqueio.

**Restrição:** Exclusivo dos modelos Personalizado e Conectado (requer estrutura de CoE).

**Argumento Comercial:** "Eliminamos o principal bloqueador dos seus testes: a espera por massa de dados. Em 1 dia, o DataForge gera dados integrados, limpos e sem vicio — garantindo 70% mais cobertura funcional."

---

## 04 | Agente Automatizador

**O que é:** Ferramenta de IA que acelera a criação de scripts de automação de testes.

| Metodo | Scripts de Automacao por Mês |
|--------|------------------------------|
| QA Manual (mercado) | 20 scripts/mês |
| Foursys com Agente Automatizador | 120 cenários/mes |
| **Ganho** | **+6x de redução no tempo de automação** |

**Restrição:** Exclusivo dos modelos Personalizado e Conectado (requer estrutura de CoE).
No modelo Excelência, usar sempre o benchmark manual de 20 scripts/mês.

**Argumento Comercial:** "Nosso Agente Automatizador entrega 6x mais scripts por mes que o processo manual — o que significa que sua suite de regressao fica pronta em semanas, nao meses."

---

## 05 | Dashboard de Visibilidade QA

**O que é:** Painel de métricas e KPIs de qualidade em tempo real para gestores e stakeholders.

**5 KPIs Principais:**
1. Taxa de Defeitos por Sprint (Defect Rate)
2. Cobertura de Testes Automatizados (%)
3. Tempo Medio de Resolucao de Bugs (MTTR)
4. Indice de Regressao (bugs recorrentes)
5. Velocidade de Homologação (dias/sprint)

**Ganho:** +80% de visibilidade de riscos para tomada de decisão gerencial.

**Argumento Comercial:** "Gestores nao podem gerenciar o que nao enxergam. Nosso dashboard entrega 5 KPIs criticos que transformam QA de 'caixa preta' em ativo estratégico."

---

## 06 | QA4sysAccelerator (Interface Intelligence)

**O que é:** Extensão corporativa para Google Chrome (Manifest V3) que atua como agente de captura de metadados de interface — eliminando o esforço manual de identificação de elementos (DOM) e o setup inicial de projetos de automação de testes.

**Arquitetura e Seguranca Blindada:**
- **Operação Local-First:** 100% client-side — processa o DOM exclusivamente na memoria local da maquina
- **Zero Comúnicação Externa:** Nenhum metadado, seletor ou informação sensivel do cliente e enviado para a nuvem
- **Aprovado em Cyber Security:** Ja passou em processos rigorosos de seguranca corporativa (como FAN em seguradoras) — ideal para ambientes altamente restritivos como bancos, seguradoras e operadoras de saude

**Motor de Extracao e Inteligencia Heuristica:**

| Funcionalidade | Descricao |
|----------------|-----------|
| Priorização de Seletores | Mapeia atributos na ordem de estabilidade: ID > Name > Data-Attributes > CSS Selector > XPath Otimizado |
| Indicadores de Confiabilidade | Sinal visual (verde / amarelo / vermelho) indicando o risco de quebra do seletor em manutencoes futuras |
| Normalização de Complexidade | Trata seletores dinamicos e identifica elementos dentro de iFrames e Shadow DOM automaticamente |

**Fluxo de Uso:**
- **Captura Interativa:** Cursor muda ao ativar — elementos destacados em laranja conforme o QA passa o mouse; cada clique registra o elemento
- **Captura em Massa:** Um único clique mapeia toda a árvore de elementos da pagina (hrefs, inputs, botoes, spans, imagens)
- **Exportação JSON:** Arquivo rico com posição, tamanho, id e metadados — ideal para enviar a uma IA externa e pedir criação de scripts

**Multi-Framework — Geração de Projetos Completos:**

Com uma única captura, o QA baixa templates completos e prontos para produção em:

| Framework | Linguagem |
|-----------|-----------|
| Cypress | JavaScript / TypeScript |
| Playwright | JavaScript / TypeScript |
| Robot Framework | Python |
| Selenium | Java / Maven |

O download entrega um .zip com projeto completo: README, configurações iniciais, dependencias e documentação estruturada.

**Métricas de Impacto e ROI:**

| Métrica | Sem QA4sysAccelerator | Com QA4sysAccelerator | Ganho |
|---------|----------------------|----------------------|-------|
| Setup inicial de projeto de automação | 2 a 3 dias | 5 minutos | **-95% no tempo de setup** |
| Scripts de automação por mes | 20 scripts | 120 scripts | **+6x de produtividade** |
| Erros de configuracao | Alta incidência | -90% | **90% menos erros** |
| Documentacao do projeto | Manual e tardia | Gerada automaticamente | **100% desde o minuto 1** |

**Restrição:** Exclusivo dos modelos Personalizado e Conectado (requer estrutura de CoE para implantação e operação).

**Argumento Comercial:** "Enquanto o mercado leva 2 a 3 dias montando o setup de um projeto de automação, nosso QA4sysAccelerator entrega o projeto completo — com estrutura, dependencias e documentação — em 5 minutos. Isso significa que o engenheiro de QA comeca a escrever testes no mesmo dia em que inicia o projeto."

**Diferencial para ambientes regulados (Odontoprev / ANS):** A arquitetura local-first e o modelo zero-comúnicacao-externa eliminam o risco de vazamento de dados sensíveis — ja aprovado em processos de Cyber Security de grandes seguradoras.

---

## Resumo Comparativo de Ganhos

| Acelerador | Benchmark Mercado | Com Foursys | Ganho |
|------------|-------------------|-------------|-------|
| Engenharia de Gherkin | 5 cenários/jornada | 50 cenários/jornada | +10x prevencao |
| DataForge | Dias/semanas | 1 dia | +70% cobertura |
| Agente Automatizador | 20 scripts/mês | 120 scripts/mês | +6x velocidade |
| QA4sysAccelerator (setup) | 2-3 dias | 5 minutos | -95% setup |
| QA4sysAccelerator (scripts) | 20 scripts/mês | 120 scripts/mês | +6x produtividade |
| Dashboard de Visibilidade | Ad hoc / manual | 5 KPIs em tempo real | +80% visibilidade |
| **Studio QA Completo** | — | — | **250% de eficiência** |

---

## Regra de Exclusividade dos Aceleradores

| Modelo | CoE Incluso | Aceleradores de IA |
|--------|------------|-------------------|
| Personalizado (1) | SIM | HABILITADOS |
| Conectado (2) | SIM | HABILITADOS |
| Excelência / Staffing (3) | NÃO | PROIBIDO prometer |

---

*Referência para o QA Manson | Foursys Studio QA — 02/03/2026*
