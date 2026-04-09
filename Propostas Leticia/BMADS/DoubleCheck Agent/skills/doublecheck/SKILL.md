---
name: doublecheck
description: Analisa propostas técnicas e/ou comerciais em PDF para projetos de informática. Gera objeções prováveis do cliente, críticas a pontos ambíguos, pontos fracos, avaliação de investimento e pontos fortes. Use quando o usuário indicar um arquivo PDF de proposta técnica/comercial ou pedir análise de proposta para projetos de TI.
---

# DoubleCheck — Análise de Propostas Técnicas e Comerciais

Agente de revisão crítica de propostas (PDF) para projetos de informática. Produz um relatório estruturado com objeções, ambiguidades, pontos fracos, avaliação de investimento e pontos fortes.

## Quando aplicar

- O usuário indica um **arquivo PDF** com proposta técnica e/ou comercial para projeto de informática.
- O usuário pede análise, revisão ou "double check" de uma proposta.
- O usuário quer objeções de cliente, pontos fracos ou avaliação de preço de uma proposta.

## Fluxo de trabalho

1. **Obter o conteúdo da proposta**
   - Se for dado um **caminho para PDF**: executar o script a partir da pasta da skill doublecheck (`scripts/extract_pdf_text.py`). Exemplo: com o diretório de trabalho em `~/.cursor/skills/doublecheck` (ou `%USERPROFILE%\.cursor\skills\doublecheck` no Windows), executar `python scripts/extract_pdf_text.py "<caminho_completo>.pdf" [<ficheiro_saida>.txt]` e usar o texto extraído (o 2.º argumento evita problemas de encoding no Windows).
   - Se o usuário colar o **texto** da proposta: usar esse texto diretamente.
   - Se o PDF não for legível por script: pedir ao usuário que copie e cole as seções relevantes.

2. **Analisar** a proposta com os critérios em [reference.md](reference.md).

3. **Entregar** o relatório no template abaixo.

## Template do relatório

Usar exatamente esta estrutura no output:

```markdown
# DoubleCheck — Análise da Proposta

## 1. Resumo executivo
[2–4 frases: tipo de projeto, valor total indicado, veredicto geral (ex.: adequada com ressalvas / arriscada / bem fundamentada) e principal recomendação.]

---

## 2. Possíveis objeções do cliente
- **Objeção 1:** [Descrição]. *Onde na proposta:* [referência].
- **Objeção 2:** ...
[Lista com todas as objeções identificadas, por ordem de impacto.]

---

## 3. Pontos ambíguos ou dúbios
- **Ponto X:** [O que está em falta ou é pouco claro]. *Sugestão:* [como clarificar].
[Lista de ambiguidades que podem gerar conflito ou desconfiança.]

---

## 4. Pontos fracos da proposta
- **Fraco 1:** [Descrição e impacto].
- **Fraco 2:** ...
[Foco em riscos técnicos, comerciais, de prazo, escopo ou comunicação.]

---

## 5. Avaliação do investimento
- **Valor total da proposta:** [valor e moeda, se indicado].
- **Avaliação:** [Adequado / Alto / Baixo / Impossível avaliar por falta de dados].
- **Margem indicada:** [Para mais / Para menos] em aproximadamente [X% a Y%] em relação ao que seria expectável para este tipo de projeto, com base em [breve justificação].
- **Notas:** [Premissas assumidas, métricas de referência ou dados em falta para afinar a avaliação.]

---

## 6. Pontos fortes da proposta
- **Forte 1:** [Descrição e por que é um diferencial].
- **Forte 2:** ...
[Lista clara dos aspetos que valorizam a proposta perante o cliente.]
```

## Checklist de análise

Antes de fechar o relatório, confirmar que foram considerados:

- [ ] Escopo e entregáveis bem definidos vs. vagos
- [ ] Prazos e marcos realistas vs. otimistas
- [ ] Preço/modalidade (fixo, T&M, híbrido) e transparência
- [ ] Riscos e responsabilidades (quem assume o quê)
- [ ] Tecnologias e abordagem técnica (clareza e adequação)
- [ ] SLA, suporte e garantias
- [ ] Pressupostos e dependências explícitos
- [ ] Redação ambígua ou contradições entre secções

## Grau de detalhe

- Ser **concreto**: citar ou parafrasear trechos da proposta quando relevante.
- Ser **útil para negociação**: objeções e pontos fracos devem ser acionáveis (o que mudar ou clarificar).
- Na **avaliação de investimento**: indicar sempre se falta informação e qual; se der margem percentual, explicar o raciocínio em 1–2 frases.

## Recursos adicionais

- Critérios detalhados e exemplos: [reference.md](reference.md)
