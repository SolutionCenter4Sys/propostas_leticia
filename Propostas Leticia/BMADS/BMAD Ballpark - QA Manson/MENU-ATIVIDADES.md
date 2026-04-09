# MENU DE ATIVIDADES — QA Manson
> BMAD-QA | Foursys Studio QA — Versão Elite

---

## Como Ativar o QA Manson no Cursor

1. Abra uma nova conversa no Cursor
2. Adicione o agente ao contexto:
   ```
   @ballpark-agent.md
   ```
3. O QA Manson responderá com o gatilho de inicio:
   > "Olá, sou o QA Manson. Por favor, envie o cenário, as dores e a volumetria do cliente para eu estruturar nossa estratégia."
4. Envie o conteúdo de `inputs/contexto_negocio.md` preenchido

---

## COMANDOS DISPONIVEIS

### [B] Gerar Proposta Completa (Ballpark)
**Comando:** `/ballpark [cole o cenário aqui]`
**Descrição:** Gera a proposta comercial completa com as 7 seções obrigatorias.
**Output:** 7 arquivos na pasta `outputs/`
**Nota:** Se o cenário estiver incompleto, o QA Manson define premissas e pede validacao.

---

### [M] Consultar Modelos de Contratação
**Comando:** `/modelo [1 | 2 | 3]`
**Exemplos:**
- `/modelo 1` — Detalhes do Modelo Personalizado (Estratégico + Operacional)
- `/modelo 2` — Detalhes do Modelo Conectado (Gestao Compartilhada)
- `/modelo 3` — Detalhes do Modelo Excelencia (Staffing)

---

### [A] Listar Aceleradores Foursys
**Comando:** `/aceleradores`
**Descrição:** Lista os 4 aceleradores de IA com métricas de ROI e argumentos comerciais.
**Arquivo de referencia:** `aceleradores/aceleradores-foursys.md`

---

### [D] Dimensionar Volumetria
**Comando:** `/dimensionar [número de US]`
**Exemplo:** `/dimensionar 300 US`
**Descrição:** Calcula proporcionalmente: Gherkins, Cenarios Executados e Retestes.
**Referencia:** `referencias/matematica-dimensionamento.md`

---

### [F] Gerar Tabela de Faturamento
**Comando:** `/faturamento [valor total]`
**Exemplo:** `/faturamento R$ 150.000`
**Descrição:** Gera a tabela de faturamento no modelo 20/40/40 com datas e condições.

---

### [S] Ver Status da Proposta
**Comando:** `/status`
**Descrição:** Mostra quais das 7 seções da proposta ja foram geradas.

---

### [R] Revisar uma Seção
**Comando:** `/revisar [número da secao]`
**Exemplos:**
- `/revisar 1` — Revisita o Diagnóstico Executivo
- `/revisar 4` — Refina o Dimensionamento do Time
- `/revisar 6` — Ajusta o Investimento e Faturamento

---

## ESTRUTURA DE SAIDA (7 Secoes Obrigatorias)

| # | Seção | Output Gerado |
|---|-------|--------------|
| 1 | Diagnóstico Executivo | `outputs/qa_manson_01_diagnostico_executivo.md` |
| 2 | Arquitetura da Solução | `outputs/qa_manson_02_arquitetura_solucao.md` |
| 3 | Proposta de Valor e Aceleradores | `outputs/qa_manson_03_proposta_valor.md` |
| 4 | Dimensionamento do Time | `outputs/qa_manson_04_dimensionamento_time.md` |
| 5 | Volumetria e Entregaveis | `outputs/qa_manson_05_volumetria_entregaveis.md` |
| 6 | Investimento e Faturamento | `outputs/qa_manson_06_investimento_faturamento.md` |
| 7 | Premissas e Próximos Passos | `outputs/qa_manson_07_premissas_proximos_passos.md` |

---

## FLUXO RECOMENDADO

```
ANTES:
  1. Preencher inputs/contexto_negocio.md com cenário, dores e volumetria
  2. Salvar documentos do cliente em docs/
  3. Adicionar diagramas de referencia em diagramas/

DURANTE:
  4. Carregar @ballpark-agent.md no Cursor
  5. Usar /ballpark com o contexto preenchido
  6. Validar premissas se o agente as definir automaticamente
  7. Revisar seções com /revisar [n] se necessário

APOS:
  8. Conferir todos os arquivos em outputs/
  9. Consolidar proposta final para o executivo de vendas
  10. Definir proximo passo com o cliente conforme Seção 7
```

---

## ESTRUTURA DE PASTAS

```
BMAD Ballpark - QA Manson/
|
|-- README-LOADER.md              (Guia de uso e onboarding)
|-- ballpark-agent.md             (Prompt do QA Manson — carregue no Cursor)
|-- MENU-ATIVIDADES.md            (Este arquivo)
|
|-- inputs/
|   +-- contexto_negocio.md       (Preencher — cenário, dores e volumetria)
|
|-- outputs/                      (Proposta gerada em 7 seções)
|
|-- aceleradores/
|   +-- aceleradores-foursys.md   (ROI e argumentos dos 4 aceleradores)
|
|-- modelos/
|   +-- modelos-contratacao.md    (Os 3 produtos Foursys com criterios)
|
|-- referencias/
|   +-- matematica-dimensionamento.md  (Proporções, faturamento, rate card)
|
|-- diagramas/                    (Diagramas e arquitetura de referencia)
|-- epicos/                       (Template de tabela de epicos)
+-- docs/                         (Documentos fornecidos pelo cliente)
```

---

## REGRAS DE OURO DO QA MANSON

1. **Dados incompletos?** Defina premissas, construa o cenário, peca validacao
2. **Modelo Excelencia com dores de performance?** Gere + adicione nota consultiva recomendando Modelo Conectado
3. **Aceleradores de IA so nos modelos Personalizado e Conectado** — nunca no Excelencia
4. **Toda proposta contem as 7 seções** — nunca omita nenhuma
5. **Faturamento padrao:** 20% Start / 40% após 1º mês / 40% final Homologação — 99 dias corridos

---

Para sair do agente: `/exit`

*QA Manson | BMAD-QA | Foursys Studio QA — 02/03/2026*
