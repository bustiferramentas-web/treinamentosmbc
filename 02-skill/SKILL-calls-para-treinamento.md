# Calls para treinamento (Arsenal MBC)

> Cópia do texto da skill `calls-para-treinamento` (plugin de skills da Patrícia), feita em 09/12/2026. A skill original fica no plugin, fora do disco. **O passo 6 desta cópia é o antigo ("Cruzar com o que já existe"); o texto novo e obrigatório está em `Conferência de treinamentos - etapa para a skill.md` (nesta mesma pasta) e substitui o passo 6.** O glossário `references/glossario-mbc.md` citado abaixo não está disponível aqui.

Transformar transcrição de call em treinamento publicável no Arsenal. O entregável nunca é um resumo da call: é um **recorte aproveitável**, com o trecho a cortar identificado e o conteúdo já reescrito em linguagem de treinamento.

## O que o time recebe no fim

Um arquivo markdown por lote de calls, com um bloco por treinamento:

```markdown
## Treinamento N — [Título]
**Fonte:** `nome_do_arquivo.txt`
**Corte (âncoras):** de *"frase exata do início"* → até *"frase exata do fim"*
**Posição:** início / meio / fim da call
**Projeto:** Jorge | Charles | Glay | Ismael | Mônica | Geral
**Descrição curta:** uma frase dizendo o que a pessoa vai saber fazer depois.

**Conteúdo / notas**
[o passo a passo reescrito, em markdown]
```

Numere de forma contínua entre lotes (se o último lote terminou no 42, o próximo começa no 43) e mantenha um índice no topo do arquivo.

## Por que âncoras e não minutagem

As transcrições da MBC vêm **sem marcação de tempo** (no Sales Bud, a API devolve tempo por palavra; use-o quando houver). Avise isso logo na primeira resposta do lote e entregue o corte por **frase exata de início e de fim**, que a pessoa acha com Ctrl+F ou arrastando a barra. Ofereça converter em "minuto X a Y" se um dia vier transcrição com timestamp. Nunca invente minutagem.

## Fluxo

### 1. Ler tudo antes de extrair qualquer coisa

Algumas transcrições chegam no contexto, outras só como caminho de arquivo. Leia as que faltam do disco antes de começar. Extrair sem ter lido o conjunto todo leva a treinamento duplicado e a escolher a call errada como fonte.

### 2. Identificar os blocos que valem

Uma call pode render **vários** treinamentos, um só, ou nenhum. O que qualifica um bloco:

- Ensina um **procedimento repetível** (alguém vai precisar fazer isso de novo).
- Explica um **conceito que destrava o trabalho** (ex.: como funciona assinatura recorrente, por que o SSV tem estrutura diferente).
- Estabelece uma **regra de decisão** (ex.: matriz de reembolso por ticket e prazo).

O que **não** qualifica:

- Acompanhamento do dia (casos de alunos, "libera o acesso pro fulano", status).
- Decisão de arquitetura ainda em aberto.
- Momento em que a pessoa procura, se perde e **não chega a demonstrar** (isso é ela descobrindo ao vivo, não ensinando). Não transforme tentativa frustrada em treinamento.
- Conversa de conhecimento/onboarding, a não ser que dentro dela exista um bloco didático de verdade.

Dailies e calls de discovery quase nunca rendem. Diga isso abertamente em vez de espremer material fraco.

### 3. Escolher a melhor fonte quando o tema repete

Temas reaparecem em várias calls. Escolha **uma** fonte principal por estes critérios, nesta ordem:

1. **A explicação mais limpa**, não a mais longa. Quando a pessoa se enrola e depois alguém pede para repetir, a **segunda** explicação costuma ser a boa.
2. **A que ensina do zero**, e não a que revisa algo já feito.
3. **A mais completa em detalhe de configuração**, quando o treino depende de acertar configuração.

Use as outras calls como fonte secundária só quando acrescentarem algo que a principal não tem, e diga o que cada uma acrescenta.

### 4. Tratar os cortes com honestidade

- **Trechos partidos:** se conversa off-topic corta o assunto no meio, entregue dois segmentos (A e B) com as âncoras de cada um e avise que há conversa entre eles.
- **Reordenar:** se na call a ordem é pedagogicamente ruim (ex.: ela programa o aviso antes de mostrar a configuração), indique a ordem de edição correta (B → A) e explique por quê.
- **Trechos corridos:** quando ela acelera no fim da call porque o tempo acabou, avise que o conteúdo está completo mas apressado e pode precisar de narração na edição.
- **Intro opcional:** se em outra call existe uma fala curta que contextualiza bem (ex.: por que o método existe), ofereça como intro de 20 segundos.

### 5. Reescrever o conteúdo, não transcrever

O campo de conteúdo é material de treinamento, não ata. Reescreva em passo a passo, na ordem de execução, em imperativo. Preserve:

- **As pegadinhas**, que é onde está o valor real. Marque com ⚠️ ou ⭐. Exemplos do tipo: filtrar por produto antes de exportar da PagTrust; cadastrar como membro e não direto no grupo de acesso; zerar a planilha de bônus antes da imersão; o reembolso remove o acesso e precisa religar.
- **Os motivos.** "Sempre marque reembolsado e chargeback" vira muito mais forte com "é isso que tira o acesso de quem pediu reembolso".
- **Os casos reais que deram errado**, porque é o que faz a regra colar.

Corte: piada interna, problema de conexão, doença, conversa sobre família, o "deixa eu achar aqui".

### 6. Cruzar com o que já existe (VERSÃO ANTIGA; use a nova do arquivo ao lado)

Antes de fechar o lote, compare com os treinamentos anteriores e sinalize:

- **Supersessão:** o novo cobre tudo do antigo e mais. Diga qual aposentar (ex.: um diagnóstico de acesso completo aposenta um que só tratava e-mail errado).
- **Complemento:** um fecha o que ficou pela metade no outro (ex.: subdomínio em um, redirecionamento em outro).
- **Reforço:** o novo cita algo já ensinado. Referencie em vez de repetir.
- **Arquivo duplicado:** a mesma sessão às vezes vem em duas transcrições com nomes diferentes. Compare o começo dos arquivos, e se forem a mesma call, trate como um só e avise.

### 7. Fechar o lote

Termine com: lista enxuta do que saiu, o que não rendeu e por quê, pendências de confirmação (nome de pessoa ou ferramenta que ficou duvidoso) e as fusões sugeridas. Não repita no chat o conteúdo que já está no arquivo.

## Nomes e termos

As transcrições distorcem nomes o tempo todo. **Corrija sempre**, sem perguntar, os que estão no `references/glossario-mbc.md`. Leia esse arquivo antes de escrever o primeiro treinamento do lote.

Se um nome aparecer distorcido e não estiver no glossário, escreva a melhor interpretação e marque *(confirmar)*. Quando a pessoa confirmar, corrija em **todos** os arquivos já entregues, não só no novo, e acrescente ao glossário.

## Separar por público

O Arsenal separa treinamento por projeto e por função. Marque cada treinamento como:

- **CS / linha de frente:** quem atende aluno (acesso, reembolso, direcionamento, agendamento).
- **Ops / automação:** quem mexe em n8n, integrações, domínios, estrutura de produto.
- **Produto:** quem monta material, área de membros, trilhas.

Isso evita mandar treino de blueprint de automação para quem só responde WhatsApp.

## Quando perguntarem "de qual call pego esse?"

Responda direto com a call recomendada, as âncoras, e por que as outras não servem. Se o trecho estiver partido, entregue os dois segmentos. Se houver uma variação por projeto (Jorge de um jeito, Charles de outro), diga onde está cada uma. Não remonte o arquivo inteiro se a pergunta foi só sobre a fonte, a não ser que peçam.

## Exemplo de bloco pronto

```markdown
## Treinamento 15 — Fluxo de reembolso do "1º lugar" do Virada Shopee
**Fonte:** `GS_Produto_CS__2_.txt`
**Corte (âncoras):** de *"eu também queria passar pra você agora. Pra você ficar com a parte do reembolso do primeiro lugar"* → até *"...a pessoa já sabe que foi ela, tá?"*
**Posição:** meio da call
**Projeto:** Glay · CS
**Descrição curta:** O passo a passo do reembolso do aluno que fica em 1º lugar, incluindo como reembolsar sem deixar a aluna sem acesso.

**Conteúdo / notas**
- **Como chega a demanda:** o telefone dispara automaticamente o aviso de quem ficou em 1º lugar. A partir daí há até 48h para reembolsar.
- **Na Guru:** buscar a pessoa, filtrar pelos últimos 28 dias (o filtro padrão corta as vendas recentes), achar a compra aprovada, Reembolsar, colocar o motivo.
- ⚠️ **Pulo do gato:** o reembolso está vinculado à Curseduca, então a aluna perde o acesso. Re-adicione ao grupo de acesso Virada depois. Pode levar cerca de 30 min, e cartão demora mais.
- **Avise antes:** dizer que ela pode receber um e-mail de cancelamento e ficar algumas horas sem acesso evita o susto do "por que fui reembolsada?".
```

Repare no que esse exemplo faz: o passo a passo está na ordem de execução, a pegadinha está destacada, o motivo aparece junto da regra, e nada da conversa em volta sobrou.
