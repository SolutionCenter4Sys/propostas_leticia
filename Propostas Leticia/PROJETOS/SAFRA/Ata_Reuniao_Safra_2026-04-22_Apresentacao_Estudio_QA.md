# Ata de Reunião — Apresentação Estúdio de Qualidade Foursys

**Cliente:** Banco Safra
**Data:** 22/04/2026
**Horário:** 15:04 — 15:54 (duração: 50min27s)
**Local:** Microsoft Teams (call remota)
**Assunto:** Apresentação do Estúdio de Qualidade / Test Automation da Foursys e discussão de modelo de contratação

---

## 1. Participantes

### Banco Safra
- **Eric Souza** — Solution Center (host)
- **Anne Guimarães** — saiu aos ~30min para outra reunião
- **Bruno Aguiar** — Arquiteto do banco (entrou aos ~23min)

### Foursys
- **Marcelo Henrique Rodrigues** — Condução comercial
- **Letícia Gonçalves de Oliveira** — Apresentação do estúdio (Pré-vendas / Designer)
- **João Paulo Voss Duarte** — Especialista técnico QA
- **Gustavo de Queiroz Pereira** — COE de Qualidade

---

## 2. Contexto

Reunião convocada pela Foursys para apresentar ao time do Safra as novidades do **Estúdio de Qualidade**, com foco em automação de testes, aceleradores baseados em IA e dashboard de indicadores. O Safra demonstrou interesse em avaliar a aderência do modelo à sua operação on-premise e à padronização de QAs já em andamento com outras consultorias.

---

## 3. Tópicos Apresentados

### 3.1 Estrutura do Estúdio de Qualidade
O estúdio é dividido em duas torres:
- **COE (Centro de Excelência):** monitora equipes, aplica padrões e metodologias, administra templates e ferramentas.
- **CSC (Torre de Execução):** atua diretamente nas squads com automação, testes funcionais, não funcionais e QA end-to-end.

### 3.2 Framework Shift-Left Testing
Atuação do QA desde o **upstream** (entendimento com negócio, validação de requisitos, planejamento) até o **downstream** (execução de testes e certificação com merge/GMUD). Cada esteira possui aceleradores próprios.

### 3.3 Aceleradores e Agentes de IA
| Acelerador | Função |
|---|---|
| **Agente Entrevistador** | Prepara perguntas/respostas para entrevistas com área de negócios |
| **Analista Gerador de Gherkin + Validador de US** | Leem documentação (ou código, via engenharia reversa) e geram cenários BDD (positivo, negativo, regressivo) |
| **DataForge** | Gera massa sintética realista para bancos relacionais, não-relacionais e backends com mock |
| **Plugin de Automação Front-end (extensão Chrome Foursys)** | Captura elementos da tela e converte em código Playwright, Cypress, Robot ou Selenium. Sinaliza estabilidade dos seletores (ID, XPath) |
| **Integração com IA na ferramenta** | Opcional; via chave OpenAI gera cenários e códigos direto dentro da extensão |
| **Certificação com automação (caminho crítico)** | Roda automação no merge para GMUD e apoia decisão de Go / No-Go |
| **Dashboard de KPIs do COE** | Planejado x realizado, bugs em desenvolvimento, responsáveis, desvios e visão executiva |

### 3.4 Demonstração Prática
- Captura de elementos em uma tela de reembolso e geração de código Cypress/Playwright pela extensão.
- Execução de 3 agentes no Cursor (Gherkin Generator, DataForge, Playwright Agent) gerando documentação BDD, massa de dados e script executando com screenshots de evidência.
- Apresentação do dashboard com indicadores e observabilidade executiva.

---

## 4. Dúvidas e Esclarecimentos

| Ponto levantado | Quem | Resposta Foursys |
|---|---|---|
| Quais ferramentas em cada etapa do fluxo | Anne | Detalhadas por esteira (ver item 3.3) |
| Compliance/segurança da extensão Chrome | Eric / Bruno | Armazenamento apenas em storage local do navegador; sem comunicação externa. Já homologada em compliance de bancos no Brasil e na Alemanha (HQ de cliente) |
| QA atual da Foursys (João Tiago) já possui acesso aos aceleradores | Bruno | Não — contratação atual é separada; o programa precisa ser negociado à parte |
| Custo das ferramentas | Eric | Inclusas no modelo de contratação do QA via COE, sem custo adicional |
| Extensão do uso para outras consultorias (ex.: SF) | Bruno | Sem limitação por parte da Foursys; depende das licenças que o Safra liberar |
| Infraestrutura (Safra é **on-premise**, sem cloud para dados sensíveis) | Bruno | Foursys consegue implantar aceleradores no ambiente do cliente; já feito em outros clientes bancários |
| Agentes de IA usam dados sensíveis? | Eric | Não — DataForge gera dados fictícios; skills do Cursor são `.md` locais, sem comunicação externa; podem rodar em qualquer modelo (inclusive Copilot já liberado no Safra) |
| Métricas sobre incidentes/bugs após uso da IA | Bruno | Não houve aumento de bugs; ganho principal foi de produtividade. QA humano sempre revisa outputs da IA (double-check) |
| Oferta de padronização de QAs (KPIs, modelo de trabalho) | Gustavo | COE pode ofertar esse serviço abrangendo todas as consultorias atuando no Safra |

---

## 5. Contexto Complementar do Cliente (Bruno Aguiar)
- Safra está **padronizando os QAs** em conjunto com outra consultoria (SF), usando **Selenium + Jenkins + Jira** como base herdada da antiga consultoria (Metrics).
- Ambiente predominantemente **on-premise**, com restrições para dados em cloud.
- Há interesse em unificar o modelo de trabalho de QA independentemente do fornecedor.

---

## 6. Encaminhamentos e Próximos Passos

Foursys ficou de enviar para **Bruno Aguiar** e **Eric Souza**:

1. **Proposta comercial completa**, contemplando:
   - Pacote fechado do programa do Estúdio de Qualidade.
   - Opções modulares (ex.: somente IA, somente dashboard, somente plugin de automação).
   - Precificação de cada opção.
2. **Mapeamento de infraestrutura** das ferramentas:
   - Quais **precisam** ficar em cloud Foursys.
   - Quais podem ser implantadas **on-premise no Safra**.
   - Quais são indiferentes (sem tráfego de dados sensíveis).
3. **Material com métricas dos aceleradores** (ganhos de produtividade por agente — escrita de cenários, massa de dados, automação, execução com IA, dashboard).
4. **Oferta COE de padronização de QAs e KPIs**, abrangendo Foursys e demais consultorias/vendors que atuam no banco.

**Canal de contato:** Marcelo Rodrigues disponibilizou e-mail e WhatsApp para agilizar andamento.

---

## 7. Responsáveis pelos próximos passos

| Ação | Responsável | Prazo |
|---|---|---|
| Elaboração da proposta comercial (pacote completo + modulares) | Marcelo / Letícia | A definir — "o mais breve possível" |
| Levantamento de infraestrutura por ferramenta | Letícia + João Paulo | Junto à proposta |
| Envio do material de métricas dos aceleradores | Marcelo | Junto à proposta |
| Envio da proposta por e-mail | Marcelo | Junto à proposta |

---

*Ata registrada por Letícia Gonçalves de Oliveira com base na transcrição oficial da reunião.*
