---
name: acp360-grupos-waid-renovacao
description: "Quais grupos de acesso da Waid do Charles (ACP 360) contam como ACP, quem é vitalício e quem renovou; regra dos 2 anos de comunidade"
metadata:
  node_type: memory
  type: project
  originSessionId: e32480b2-4ef7-410f-b5d2-294b2b0bf60e
  modified: 2026-12-08T19:32:54.189Z
---

Waid do Charles França (ACP 360). Grupos de acesso que são "a mesma coisa do ACP" (confirmado pela Patrícia em 08/12/2026): 1 (ACP 360º), 10 (OFERTA BLACK FRIDAY), 25 (ACP 360º | 6 meses), 27 (Vitalício 2026), 28 (Núcleo ACP 360 - Vitalício 2026 | Renovação). Os demais (Consultor Escalável, IA, Masterclass etc.) não entram.

- Vitalício = grupos 10, 27, 28 (sem vencimento). Quem é vitalício tem 2 anos de acesso à comunidade e às aulas ao vivo, e nunca entra na cadência nem na remoção (aprovacao = excecao no painel).
- Grupo 15 "Lançamento - O ano do Consultor" = quem renovou (informado em 08/12/2026). Já cruzado: 16 alunos movidos para Renovou + exceção. Grupo 25 (6 meses) NÃO é vitalício: só acesso de 6 meses, sem 2 anos de comunidade; quem está nele e tem acesso ativo só não entra na renovação até vencer (1 aluna, Seilha, vence 21/01/2027, deixada como pendente). Grupo 1 (ACP 360º): cruzados em 08/12/2026 os 220 com acesso ativo (filtro expiresSince); só 4 coincidiram com o painel. Quem tem acesso ativo em qualquer grupo ACP não é vencido, mesmo que o painel diga que sim (o expirou_em dos importados é impreciso). Outras ofertas fora dos grupos 1/10/15/25/27/28 ainda não foram checadas.
- O MCP da Waid do Charles é o servidor cf342ef0...; o a10070c5... é de OUTRA plataforma (TikTok/Cash Pró). A conexão do cf342 caiu em 08/12 e precisa ser reconectada.

**Why:** a Patrícia Ribeiro (vitalícia) foi removida por engano pelo robô de renovação.
**How to apply:** antes de cadência ou remoção, cruzar com esses grupos; aluno com acesso ativo em qualquer um deles não é "expirado".
