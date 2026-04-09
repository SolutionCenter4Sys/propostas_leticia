# Avaliação do Código — DoubleCheck

**Objeto:** Agente DoubleCheck (agente, skill, script de extração PDF, reference)  
**Data:** 13/03/2026

---

## 1. Resumo executivo

O DoubleCheck é composto por quatro artefactos: o **agente** (`~/.cursor/agents/doublecheck.md`), a **skill** (`~/.cursor/skills/doublecheck/SKILL.md`), o **script** de extração de PDF (`scripts/extract_pdf_text.py`) e o **reference** (`reference.md`). A avaliação conclui que o código está bem estruturado e alinhado ao objetivo (análise de propostas e geração de relatório), mas há **inconsistências entre agente e skill** (template e fluxo desatualizados na skill) e **pequenas melhorias** possíveis no script e na documentação. Recomenda-se alinhar a skill ao agente e documentar o caminho do script no agente de forma portátil.

---

## 2. Objeções (perspetiva de quem usa o código)

- **Objeção 1:** "O caminho do script está hardcoded para um utilizador (`C:\Users\MarceloLopes\...`); noutro PC ou utilizador o agente falha." *Onde:* `doublecheck.md`, linha do comando `python "C:\Users\MarceloLopes\.cursor\skills\doublecheck\scripts\extract_pdf_text.py"`.
- **Objeção 2:** "Skill e agente dizem coisas diferentes (ex.: secção 2 'Possíveis objeções' vs 'Objeções do cliente'; falta secção 7 e pergunta de tema na skill)." *Onde:* comparação entre `SKILL.md` e `doublecheck.md`.
- **Objeção 3:** "Não está claro onde colocar os logos tema_claro/tema_escuro para o HTML gerado." *Onde:* instruções do agente sobre "ficheiro adequado ao tema ativo" sem path de exemplo no projeto.

---

## 3. Pontos ambíguos ou dúbios

- **Ponto 1:** Na skill, o comando do script não menciona o segundo argumento (ficheiro de saída), embora o script o suporte. *Sugestão:* Atualizar a skill para `extract_pdf_text.py "<pdf>" "<saida>.txt"` quando for necessário evitar problemas de encoding no Windows.
- **Ponto 2:** O agente diz "guardar o HTML no mesmo diretório da proposta ou no diretório atual do workspace" sem definir prioridade se ambos forem diferentes. *Sugestão:* Especificar: "no mesmo diretório do PDF da proposta, ou no diretório atual do workspace se não houver PDF."
- **Ponto 3:** "Se existir apenas um logo no projeto" — não está definido onde o agente deve procurar (raiz do projeto, `assets/`, etc.). *Sugestão:* Indicar uma pasta padrão (ex.: `assets/` ou `img/`) e nomes sugeridos (`logo-foursys-tema-claro.png`, `logo-foursys-tema-escuro.png`).

---

## 4. Pontos fracos do código

- **Fraco 1:** **Skill desatualizada em relação ao agente:** A skill ainda usa "Possíveis objeções do cliente", não menciona a regra de não duplicação, não inclui a secção 7 (Sugestões de mudanças), nem a pergunta sobre tema claro/escuro nem a geração de HTML. Quem usar só a skill (sem o agente) não segue o fluxo completo. *Impacto:* Comportamento inconsistente conforme o contexto (skill vs agente).
- **Fraco 2:** **Caminho absoluto do script no agente:** O comando Python usa `C:\Users\MarceloLopes\.cursor\skills\doublecheck\scripts\extract_pdf_text.py`, o que não é portável. *Impacto:* Falha noutros utilizadores ou em Linux/Mac.
- **Fraco 3:** **Script sem tratamento de ficheiro inexistente:** Se o path do PDF for inválido, o `PdfReader(path)` levanta exceção e o script devolve uma mensagem genérica; não distingue "ficheiro não encontrado" de "PDF corrompido". *Impacto:* Mensagens de erro menos úteis para o utilizador.
- **Fraco 4:** **Docstring do script desatualizada:** A docstring diz "Uso: ... [ficheiro_saida.txt]" apenas na assinatura; a primeira linha ainda diz apenas um argumento. *Impacto:* Leitura confusa ao inspecionar o ficheiro.

---

## 5. Avaliação (esforço / qualidade)

- **Escopo avaliado:** 4 ficheiros (agente, skill, script, reference); ~250 linhas no total.
- **Avaliação:** O código está **adequado** ao objetivo e bem organizado. A relação agente (prompt) vs skill (instruções) vs reference (critérios) está clara; o script é simples e cumpre a função.
- **Margem:** Nenhuma alteração obrigatória para funcionar no cenário atual; as melhorias são para **robustez e consistência** (skill alinhada, path portátil, mensagens de erro e docstrings).
- **Notas:** A avaliação não cobre execução em runtime (ex.: testes com um PDF real); foca estrutura, consistência e manutenção.

---

## 6. Pontos fortes do código

- **Forte 1:** **Separação de responsabilidades:** Agente (fluxo e decisões), skill (quando aplicar e template), reference (critérios de análise), script (extração PDF). Facilita manutenção.
- **Forte 2:** **Template do relatório bem definido:** Secções 1–7 com descrições claras; regra de não duplicação explícita no agente; sugestões de mudanças como secção dedicada.
- **Forte 3:** **Script resiliente no Windows:** Uso de ficheiro de saída em UTF-8 e remoção de caracteres Unicode problemáticos evita erros de encoding na consola.
- **Forte 4:** **Reference.md reutilizável:** Critérios de objeções, ambiguidades, fracos, investimento e fortes aplicáveis a qualquer proposta; linguagem neutra.
- **Forte 5:** **Fluxo explícito no agente:** Passos 1–5 (obter proposta, analisar, sugestões, perguntar tema, entregar markdown + HTML) deixam o comportamento previsível.
- **Forte 6:** **Pergunta sobre tema:** Instrução clara para sempre perguntar "tema claro ou escuro" antes de gerar o HTML, alinhada ao pedido do utilizador.

---

## 7. Sugestões de mudanças

- **Sugestão 1:** **Alinhar a skill ao agente** — Atualizar `SKILL.md` com: secção "Objeções do cliente" (só objeções), regra de não duplicação, secção 7 "Sugestões de mudanças", pergunta sobre tema claro/escuro e geração de HTML. Assim, skill e agente refletem o mesmo comportamento.
- **Sugestão 2:** **Tornar o path do script portátil no agente** — Usar variável de ambiente (ex.: `CURSOR_SKILLS_HOME` ou `DOUBLECHECK_SKILL_PATH`) ou instruir: "Executar o script a partir do diretório da skill doublecheck: `python scripts/extract_pdf_text.py ...` quando o contexto de execução for esse diretório." Alternativa: documentar que o utilizador deve substituir o path no agente pela sua instalação.
- **Sugestão 3:** **Melhorar tratamento de erros no script** — Verificar `os.path.exists(path)` antes de abrir; em exceção, verificar se é `FileNotFoundError` e devolver mensagem específica ("Ficheiro não encontrado: ...").
- **Sugestão 4:** **Atualizar docstring do script** — Incluir na primeira linha: `Uso: python extract_pdf_text.py <caminho_para_arquivo.pdf> [ficheiro_saida.txt]`.
- **Sugestão 5:** **Documentar localização dos logos no agente** — No bloco "Relatório HTML", acrescentar: "Recomenda-se colocar os logos em `assets/` do projeto ou na pasta do relatório, com nomes como `logo-foursys-tema-claro.png` e `logo-foursys-tema-escuro.png`, e usar esses paths no HTML gerado."

---

*Relatório gerado no âmbito da avaliação do código do agente DoubleCheck.*
