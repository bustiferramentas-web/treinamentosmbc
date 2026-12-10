# Arsenal MBC: pacote de continuidade

Atualizado em 09/12/2026. Esta pasta reúne tudo o que foi construído e combinado sobre o Arsenal, para a Patrícia continuar em qualquer Claude (Claude Code, Cowork, claude.ai) sem perder contexto.

**Como usar:** abra um Claude novo, anexe/aponte esta pasta e cole o texto de `07-PROMPT-PARA-COLAR.md`. Ele manda o Claude ler este arquivo primeiro.

---

## 1. O que é o Arsenal

Aplicação interna da MBC (projeto Lovable) onde o time encontra a resposta certa e atualizada para atender alunos e especialistas: treinamentos em vídeo, playbooks, respostas-padrão, acessos/credenciais, links, produtos e lançamentos. A "estrela-guia" do projeto: colaboradores atendem cada aluno e expert com a resposta certa e atualizada.

- **Projeto Lovable:** `1eb65c3c-854c-4344-b758-f1d21b2ce743`
- **Preview:** https://id-preview--1eb65c3c-854c-4344-b758-f1d21b2ce743.lovable.app
- **Banco:** Supabase gerenciado pelo Lovable. Acessível pelo conector Lovable (`query_database`, `send_message`, `read_file`).
- **Tabelas principais:** `treinamentos`, `conteudo_areas`, `conteudo_projetos`, `areas`, `projetos`, `treinamento_progresso`, `playbooks`, `respostas_padrao`, `acessos`, `links`, `produtos`, `produto_lancamentos`, `calls`, `user_roles`, `profiles`, `revisoes_treinamento` (nova).
- **Permissão:** `has_role(auth.uid(),'admin')` ou `'super_admin'`.

### Esquema de `treinamentos`
`id uuid, produto_id, titulo, descricao, conteudo_md, video_url, video_embed_url, ordem int not null, criado_por, created_at, updated_at, tipo text ('video'), duracao text ('7min'), materiais jsonb ('[]'), embedding vector (preenchido por trigger/função)`.

### Esquema de `revisoes_treinamento` (tela de aprovação)
`num int PK, lote, titulo, descricao, conteudo_md, fonte, corte, posicao, projeto_slug, funcao, tem_video, drive_id, conferencia jsonb, status ('pendente'|'aprovado'|'reprovado'|'regravar'), nota, decidido_por, decidido_em, treinamento_id (FK treinamentos, on delete set null)`. RLS só para admin/super_admin. SQL em `06-lovable-arsenal/`.

### IDs fixos
- **Área Produto & CS:** `62ef54d6-1fa7-412a-b79b-aaaf49e2545d` (outras: Comercial 4f6ec5d6-f0fe-4a27-8a85-6cab09ae5827, Marketing 1621809a-a777-4b6f-b40a-1d3b38d67d51, Operações 69763963-468c-4ec8-889a-b53527d82390, Governança 4b45c543-56ff-4894-a159-e19a1763134d)
- **Projetos:** charles-franca `003e6ba1-a31c-427d-a04d-bb136e7353ee` · dr-ismael `328e3fdf-9003-4824-8530-e714394d30cb` (inativo) · glay-souza `4c77e583-4b0c-4b0c-96c7-7d4ab3bd7c89` (inativo, saiu da MBC) · icetortas `1646aa6b-0c3e-46b2-b863-79e55277e94f` · jorge-penna `2f4128ac-c9df-4ab9-882b-02d0c818602b` · monica-costa `be12ce39-c6a5-4131-8045-deca65046075` · pri-cavichi `2a3ec3d6-85f3-4191-9783-4dbe2bc022f3`
- **URL de vídeo:** `https://drive.google.com/file/d/<driveId>/preview` (gravar igual em `video_url` e `video_embed_url`).

---

## 2. O processo (calls → treinamento → Arsenal)

1. **Fonte:** calls gravadas no **Sales Bud** (`app.salesbud.com.br`). Como ler transcrição e baixar vídeo: `01-memorias/salesbud-acesso-e-extracao.md`. Pular aulas de aluno (Mentoria, Monitoria, Networking, Mentoria Coletiva/Quinzenal).
2. **Skill `calls-para-treinamento`:** transforma a transcrição em treinamento (título, descrição curta, passo a passo reescrito, âncoras de corte, projeto, função). Texto completo em `02-skill/SKILL-calls-para-treinamento.md`. **A skill é do plugin de skills da Patrícia, não está em disco**: se o novo Claude não a tiver, use esse arquivo como instrução.
3. **Passo 6 fixo: Conferência.** Cada lote novo é cruzado com TODOS os anteriores (Repetido, Atualização, Possível conflito, Dado a confirmar, Complementa). Em conflito de regra, nunca escolher sozinho: perguntar à Patrícia. Texto em `02-skill/Conferência de treinamentos - etapa para a skill.md` (ela ainda precisa colar esse passo dentro da skill).
4. **Cortes de vídeo** com ffmpeg a partir da call original; lotes numerados continuamente. Edição "premium" (silêncios cortados, legenda queimada, capítulos) foi feita só no 256 (receita: `silencedetect` + `select`, legenda ASS com Whisper local `ggml-small-q5_1.bin`, fade).
5. **Drive:** vídeos cortados em `G:\Meu Drive\Treinamento   Produto & CS\` (subpastas por projeto: Jorge Penna, Charles França, Mônica Costa, Pri Cavichi, IceTortas, Dr. Ismael, Suporte/Produto/Ops). Mapa nº → arquivo/pasta em `03-dados/drive_map.json`; nº → ID do Drive em `03-dados/drive_ids.json`.
6. **Aprovação:** a Patrícia revisa um a um (aprovar / reprovar / regravar) e escreve nota. Antes foi um artifact privado (`03-dados/tela-aprovacao-antiga-artifact.html`, decisões em `03-dados/decisoes-aprovacao/`); agora é a página do próprio Arsenal (item 4).
7. **Publicar:** só os aprovados entram em `treinamentos` + `conteudo_areas` (+ `conteudo_projetos` quando há projeto). Gerador: `04-scripts/gen_sql.py` (modelo do SQL em `04-scripts/batch.sql`).

Numeração: Lotes 1–11 = treinamentos **51–258** (o 257 foi excluído a pedido). **Próximo: Lote 12, começando no 259**, quando surgirem calls novas (a API do Sales Bud não tinha calls depois de 06/10/2026 na última checagem; verificar de novo).

---

## 3. Estado atual (09/12/2026)

- **92 treinamentos no Arsenal** (42 cadastrados à mão antes + 2 do Lote 11 [256, 258] + 48 aprovados dos Lotes 1–10). Lista em `01-memorias/ESTADO-ARSENAL-treinamentos-publicados.md`.
- **Fora, de propósito:** 112 (reescrever dizendo que agora é plataforma ÚNICA para todos os especialistas) e 124 (ela vai mandar uma skill existente). 257 excluído.
- **Embeddings nulos em 67 dos 92** (as 44 inseridas por mim + 256/258 + parte das antigas). Verificar se o trigger gera sozinho ou se precisa rodar a função de embeddings (assim a busca/Assistente do Arsenal acha esses treinamentos).
- **Tela de revisão no Arsenal:** página `/admin/revisao-treinamentos` (arquivo `src/routes/_authenticated/admin_.revisao-treinamentos.tsx`, link "Revisão de treinamentos" no painel admin). Botões Aprovar / Reprovar / Regravar / Voltar para pendente, atalhos A, R, G e setas, nota obrigatória para reprovar/regravar, bloco Conferência, filtros, vídeo do Drive embutido. **A tabela `revisoes_treinamento` ainda estava VAZIA em 09/12.** Para carregar: logar como admin, abrir a página e clicar em "Importar seed_revisoes.json" (arquivo em `03-dados/seed_revisoes.json`: 160 registros = 140 pendente, 15 reprovado, 5 regravar [87, 88, 89, 99, 125]). Depois conferir as contagens.
- **Reprovados/regravar e notas dela:** 51 verificar versão atualizada (existe o 193); 62 genérico/adaptar; 63 Glay saiu da MBC; 68 verificar treinamento completo; 87–89 formulário agora é no JudCalc, refazer; 99 e 125 atualizar.
- **Daniel (Produto & CS Ops) saiu da MBC** (último dia 09/12/2026 aproximadamente). Foi feito o levantamento "processos dele sem treinamento" cruzando as 436 tarefas dele no ClickUp com os treinamentos. Roteiro de gravação para ele: `05-roteiros/Roteiro de gravação com o Daniel.md` (inclui JudCalc, que não tem nenhum treinamento). A trilha de estudo para quem substituir o Daniel foi **adiada** a pedido dela ("não precisa criar as trilhas agora").

### Itens da fila (a aprovar) que cobririam lacunas do Daniel
168/196/229/167 (Hubla/Curseduca) · 174/197/228/145 (chip/API oficial) · 130/166/188 (API oficial, disparo) · 134/257 (Oráculo; o 257 foi excluído) · 164 (virada recorrente).

### Sem treinamento nenhum (lacunas confirmadas)
Revisar respostas do Oráculo (~70 tarefas) · disparos de API de lembrete · crédito na API · confirmar envio de API e grupos · abertura de grupo e troca de nome/imagem · aquecimento, carrinho aberto e downsell · Meteórico e grupos Black · virada de edição · ligação e SMS · **JudCalc inteiro**.

---

## 4. Regras de trabalho combinadas com a Patrícia

- **Português do Brasil**, tom direto. Ela é a pessoa que decide qualidade e conflito de regra.
- **Nunca citar a Patrícia** em descrição de tasks do time (nem 3ª nem 1ª pessoa). Texto impessoal. (`01-memorias/feedback_tasks-sem-citar-patricia.md`)
- **Conferência obrigatória** de cada lote contra todos os anteriores; conflito de regra → perguntar, nunca escolher. (`01-memorias/feedback_conferencia-de-treinamentos.md`)
- **Autorizado de forma permanente** (06/10/2026): baixar vídeos de calls e movê-los para a pasta do lote, em TODOS os lotes desta conversão. Mas **não** mandar URL assinada de vídeo para servidor local, nem copiar a URL assinada (o classificador negou).
- **Sem minutagem inventada:** quando a transcrição vem sem tempo, entregar âncoras por frase. Transcrições do Sales Bud têm tempo por palavra pela API.
- **Eficiência:** ela cobrou "ser mais eficiente": cortar e editar os vídeos já na primeira vez, e só mostrar para aprovação o que já está bom.
- **Nomes:** os nomes distorcidos pela transcrição se corrigem pelo glossário da skill (arquivo `references/glossario-mbc.md`, que não está em disco). Nomes novos pendentes de confirmação com ela: Pri, Gustavo, Jéssica, Marcela/Gabi, Hugo, Lê/Letícia, Daniel, Mari, Ju, Marcelo, Breno. "Busti" fica "Busti" sempre.
- **Lovable:** o agente do Lovable recusa mexer em dados direto; mudanças de tela/schema vão por `send_message` ao projeto. `query_database` do conector funcionou para inserir em `treinamentos`.
- **Não apagar nada sem confirmar.** Perguntar antes de apagar `Calls originais (vídeos)` dos lotes.

---

## 5. Pendências (ordem sugerida)

1. Patrícia importar `seed_revisoes.json` na tela de revisão e continuar aprovando. Depois: ler decisões em `revisoes_treinamento`, inserir os aprovados em `treinamentos` (+ áreas/projetos), preencher `treinamento_id`, listar os Regravar.
2. **Embeddings** nulos (67/92).
3. **112** reescrever (plataforma única) · **124** aguardando a skill dela.
4. **Vídeo novo da landing page** (editado): novo fluxo = copiar o prompt do app novo + baixar as imagens do aluno (não há mais PDF do RespondeApp), botão "Enviar para o aluno", demanda criada automaticamente no ClickUp, prazo de 5 dias úteis. Cortes a usar do Drive: 51 (00:59–12:11 da LP), 52 (12:11–38:13), 193 (D16 00:13–01:48). Originais LP.mp4/D16.mp4 sumiram do disco.
5. **Colar o passo 6 (Conferência)** dentro da skill `calls-para-treinamento`.
6. **Referências cruzadas:** textos dos treinamentos citam "Treinamento 52/73/106" etc. na numeração antiga, que pode não bater com o Arsenal.
7. **Avisos a reportar:** conflitos 211 (pode citar que Mônica é servidora?) e 223 (núcleo 1 ano/vitalício); preços em 216, 231, 241; pendências do Lote 11; desfocar/silenciar nome de aluno em 223/237 e telas em 256/258; oferta de apagar os vídeos originais das calls; se as pastas de Lote foram apagadas (já sumiram do disco, exceto `Lote 8` vazio).
8. **Roteiro do Daniel:** ela decidiu o que mandar a ele; criar tarefas de gravação no ClickUp só se ela pedir (perguntar prazo e lista).
9. **Trilha de estudo Produto & CS Ops** para quem substituir o Daniel: hoje NÃO existem tabelas de trilhas no Arsenal (checado em 09/12/2026); seria preciso criar (por exemplo `trilhas` e `trilha_itens`) via agente do Lovable. O progresso individual já fica em `treinamento_progresso`. Só quando ela pedir.

---

## 6. Conexões usadas (precisam estar ativas no Claude novo)

- **Lovable** (conector MCP): `query_database`, `read_file`, `list_files`, `send_message`, `get_project`.
- **Google Drive** (conector) e **Drive para desktop** (`G:\`): achar IDs de arquivos lendo `metadata_sqlite_db` do DriveFS em `%LOCALAPPDATA%\Google\DriveFS\<conta>` (copiar para TEMP e abrir com `text_factory` tolerante).
- **ClickUp** (conector): `clickup_filter_tasks` pede assignees como STRING (Daniel Moulaz = "118086639"), `page` começa em 0, ~100 tarefas por página, usar `include_closed`. Convenção de tasks com sigla de projeto: [PC], [JP], [MC] etc.
- **Claude in Chrome** (extensão) para o Sales Bud (login Cognito já ativo no Chrome dela).
- **Ferramentas locais:** Windows, ffmpeg/ffprobe, Python 3 (rodar com `-I` e `PYTHONIOENCODING=utf8`), Node. Sem `jq`.
- **Conectores de outras plataformas (não confundir):** o MCP da Waid do Charles (ACP 360) é outro servidor; ver `01-memorias/acp360-grupos-waid-renovacao.md`.

---

## 7. Receitas rápidas

**Contar o que está no Arsenal**
```sql
select (select count(*) from treinamentos) t, (select count(*) from revisoes_treinamento) r;
select status, count(*) from revisoes_treinamento group by status;
```

**Publicar um aprovado** (modelo; o gerador faz isso em lote)
```sql
with t as (
  insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais)
  values ($q$TÍTULO$q$,$q$DESCRIÇÃO$q$,$q$CONTEÚDO$q$,
          'https://drive.google.com/file/d/<DRIVE_ID>/preview','https://drive.google.com/file/d/<DRIVE_ID>/preview',
          0,'video','7min','[]'::jsonb) returning id),
a as (insert into conteudo_areas(tipo,conteudo_id,area_id) select 'treinamento',id,'62ef54d6-1fa7-412a-b79b-aaaf49e2545d' from t),
p as (insert into conteudo_projetos(tipo,conteudo_id,projeto_id) select 'treinamento',id,'<ID_DO_PROJETO>' from t)
select 1;
```
Conteúdo em texto simples: tirar `**`, `⭐`, trocar `⚠️` por `Atenção:`. O `count(*)` dentro do mesmo CTE mostra o valor ANTES do insert; confirmar com um select separado.

**Lote novo (12+)**: listar calls (`GET https://backend-prod.salesbud.com.br/api/meetings?limit=25&page=N&status=3`, via `javascript_tool` dentro da página) → ler transcrições → skill + conferência → cortes → Drive → carregar em `revisoes_treinamento` (ou reaproveitar a tela) → aprovação → publicar.

---

## 8. Mapa desta pasta

| Pasta | Conteúdo |
|---|---|
| `01-memorias/` | As memórias do Claude Code (Sales Bud, progresso dos lotes, conferência, regras de tasks, grupos ACP 360) + `ESTADO-ARSENAL-treinamentos-publicados.md` |
| `02-skill/` | Texto completo da skill `calls-para-treinamento` e o passo 6 (Conferência) |
| `03-dados/` | `treinos.json` (os 208 treinamentos dos lotes, com conteúdo), `seed_revisoes.json`, aprovados, decisões, conferência (pares repetidos/conflito), mapa de Drive, tela de aprovação antiga |
| `04-scripts/` | Python usados (parse, conferência, duplicados, gerar SQL, seed, cópia para o Drive) |
| `05-roteiros/` | Roteiro de gravação com o Daniel |
| `06-lovable-arsenal/` | SQL da tabela de revisão e notas do projeto Lovable |
| `07-PROMPT-PARA-COLAR.md` | Texto para começar em um Claude novo |

**Cuidados:** os scripts apontam para caminhos da máquina da Patrícia (scratchpad antigo) e podem precisar de ajuste. `treinos.json` e `seed_revisoes.json` contêm o texto dos treinamentos, incluindo nomes de alunos citados nas calls: tratar como material interno da MBC. Não há senhas nem tokens nesta pasta.
