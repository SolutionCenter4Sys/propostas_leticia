# ATA DE REUNIÃO — CoE QA Grupo Pereira

## Informações Gerais

**Data:** 09 de abril de 2026
**Assunto:** Apresentação da Oferta de Qualidade + Demonstração dos Agentes de IA
**Projeto:** Grupo Pereira — CoE QA
**Organizador:** Pierre Blaese Satiro (Grupo Pereira)
**Participantes (Foursys):** Letícia Gonçalves de Oliveira, Gustavo de Queiroz, João Paulo Voss, Adriana
**Participantes (Grupo Pereira):** Emilio Farah, Luciano Parron da Silva, Jefferson de Lima Rios, Jefter Lino Fontes, Renato Lemes Peixoto, Fernando Arce, Ivone da Cunha Fernandes

---

## Objetivo

Apresentar a oferta de qualidade da Foursys ao Grupo Pereira, com demonstração prática dos agentes de IA para aceleração de QA.

---

## Demonstrações Realizadas

### 1. Gerador de Cenários de Teste (BDD)

Gera cenários de teste no formato BDD a partir de **código-fonte ou documentação de negócio** (inclusive quando o código ainda não existe). Na demo, gerou **32 cenários** de duas telas do módulo de reembolso, com rastreabilidade ao código de origem. Exportável para Excel, HTML ou PDF.

### 2. Gerador de Massa de Dados (DataForge)

Gera massa de dados consistente com CPFs/CNPJs válidos, sem duplicidade, com semântica realista e parametrização de cenários positivos/negativos. Permite configurar volume, taxa de unicidade e tipo de dado. Funciona com bancos relacionais e não relacionais (MongoDB). Suporta workflows onde agentes trabalham em conjunto e se autocorrigem.

### 3. Plugin de Automação (Extensão Chrome/Edge)

Extensão desenvolvida pela Foursys, já homologada em compliance de diversos clientes (não captura dados sensíveis). Captura IDs, atributos e XPaths dos elementos da tela e **converte automaticamente em código** para Cypress, Playwright, Robot Framework e Selenium. Permite integração com chave de API da IA para geração de scripts na hora. Foco atual em web; frente mobile (Appium) em evolução.

### 4. Dashboard Executivo de QA e ROI

Dashboard gerencial que exibe desvios de planejamento, bugs em desenvolvimento, percentual de atividades realizadas e status de cada falha. Foco em evitar custos de retrabalho. **Emilio Farah elogiou bastante a tela**, destacando que evidencia os gargalos do projeto para a gestão.

---

## Modelo de Negócio

- Agentes e ferramentas **não são vendidos isoladamente** — vêm com o serviço de QA e equipe Foursys atuando no projeto.
- Alternativa: contratar especialista Foursys para **capacitar a equipe interna** no uso das ferramentas.
- IA utiliza GPT-5 Sonnet (padrão) com cobrança pay-as-you-go. O cliente pode **plugar suas próprias chaves de IA** (ChatGPT, Copilot), mantendo controle total dos custos.

---

## Principais Dúvidas Levantadas

| Participante | Dúvida | Resposta |
|---|---|---|
| **Jefferson** | Modelo de negócio: skills fornecidas ao cliente ou equipe dedicada? | Skills vêm com a equipe Foursys. Há opção de contratar especialista para capacitação interna. |
| **Érica** | Aceita documentação do PO como entrada (sem código)? | Sim, qualquer documentação serve como input para geração de cenários BDD. |
| **Érica** | Testes de backend/APIs e regressão de processos de integração (Airflow)? | Sim, há aceleradores para APIs. Regressão automatizada a cada deploy; fluxos não automatizáveis são documentados pelo CoE. |
| **Renato** | Migração de testes Cypress para Appium (mobile)? | Frente mobile em evolução, sem migração imediata. O plugin pode analisar testes existentes e recomendar seletores mais eficientes. Pierre levará a demanda internamente. |
| **Ivone** | Regressão funciona com regras complexas de dados? | Sim, desde que o dicionário de dados esteja bem escrito e o modelo receba ajustes finos. |
| **Ivone** | Risco de custo alto com consumo de tokens em grandes volumes? | O cliente pode plugar suas próprias licenças de IA, mantendo gestão e controle de gastos sob seu domínio. |

---

## Proposta de Degustação (PoC sem custo)

A Foursys ofertou prova de conceito gratuita com:

1. **Gerador de Cenários BDD** — a partir de documentação ou código fornecido pelo cliente
2. **DataForge** — geração de massa a partir do dicionário de dados do cliente
3. **Plugin de Automação** — para testes de front-end web (sujeito a homologação de compliance)

A PoC será realizada nas **documentações e no ambiente do próprio cliente**. Emilio Farah aprovou o que viu e avaliará internamente com a equipe para delimitar os cenários.

---

## Próximos Passos

| # | Ação | Responsável |
|---|------|-------------|
| 1 | Enviar material completo da apresentação | Foursys (Pierre / Letícia) |
| 2 | Avaliar internamente e identificar cenários para a PoC | Grupo Pereira (Emilio) |
| 3 | Avaliar viabilidade da frente de automação mobile (Appium) | Foursys (Pierre / Petrosa) |
| 4 | Definir escopo e formato da degustação | Grupo Pereira + Foursys |
| 5 | Agendar follow-up após avaliação interna | Ambos |

---

## Pontos de Atenção

| Ponto | Detalhe |
|-------|---------|
| **Automação Mobile** | GP tem necessidade de migração web → mobile (Appium); Foursys ainda não tem essa frente madura. |
| **Compliance** | Plugin precisará de homologação interna do GP antes do uso. |
| **Consumo de Tokens** | Volume de dados do GP é grande; custo de tokens é preocupação (mitigado pelo uso de chaves próprias). |
| **Acessos** | Equipe Foursys precisará de acessos a projetos e bases, envolvendo múltiplos gestores. |

---

*Ata elaborada com base na transcrição e gravações da reunião de 09/04/2026.*
