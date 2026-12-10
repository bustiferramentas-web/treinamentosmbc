---
name: feedback-conferencia-de-treinamentos
description: "Todo lote novo de treinamentos passa por conferência de repetidos, atualizados e conflitos contra tudo que já existe"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 352fd3fe-2f53-47e7-a6aa-7e901623dbd8
  modified: 2026-12-01T01:49:25.780Z
---

Em 30/11/2026 a Patrícia pediu um processo de conferência de processos repetidos ou melhorados, para evitar aulas duplicadas e informações incorretas. Ela aprovou registrar isso como etapa fixa da skill `calls-para-treinamento`.

**Why:** ao reprovar o 51, a nota dela foi "verificar se tem um treinamento atualizado desse processo". Havia o 193 (set) com fluxo novo, e outros pares repetidos ou conflitantes (96 × 189, 65 × 248, 118 × 120).

**How to apply:** em cada lote novo, comparar cada treinamento contra todos os anteriores (candidatos por similaridade + leitura do conteúdo), classificar em Repetido, Atualização, Possível conflito, Dado a confirmar ou Complementa, e mostrar na tela de aprovação (bloco Conferência, ⚠ na lista, filtro). Em conflito de regra, nunca escolher sozinho: perguntar. Texto da etapa pronto em `Conferência de treinamentos - etapa para a skill.md` na raiz do projeto. O arquivo da skill não está no disco nem como skill de workspace do Lovable, então a edição na skill em si precisa ser feita por ela. Scripts: `dup.py`, `conf.py`, `patch_html.py` no scratchpad (podem ter sido apagados). [[calls-para-treinamento-progresso]]
