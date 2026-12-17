# Lote 12: treinamentos 259–261 (calls de 16 e 17/12/2026, via Fireflies)

**Fonte:** Fireflies (não é o Sales Bud). A transcrição vem **com tempo por frase**, então os cortes abaixo usam **minutagem real** (mm:ss do vídeo da reunião).
**Status:** RASCUNHO para aprovação. Nada foi gravado no Arsenal nem em `revisoes_treinamento`.
**Fora do lote, por decisão da Patrícia:** Validação e Pendências do Catálogo (15/12) e Onboarding e Automação Operacional (17/12).

## Índice
| Nº | Título | Projeto | Função | Fonte | Corte |
|---|---|---|---|---|---|
| 259 | Liberador de bônus unificado: como liberar, ler o status e criar um bônus novo com o Claude Code | geral | CS + Ops | Liberador de Bônus Unificado (16/12, 13h15) | A 05:15–19:57 · B 19:57–36:22 |
| 260 | Dimensionar chips do SendFlow: host, disparadores, espião e API oficial por lançamento | geral | Ops | Alinhamento Automações Confê (17/12) | 05:56–27:30 |
| 261 | Criar contatos completos no Chatwoot a partir da Curseduca e da Full Funnel (fluxo n8n feito com o Claude) | geral | Ops | Integração Área de membros >< Plataforma de Pagamento (17/12) | 09:16–19:20 · 28:44–39:16 · 46:46–51:50 |

> **Nomes corrigidos (a transcrição distorce):** Chat útil / Chatult = **Chatwoot**; Fufênio / Fufenium / Fufanel / Fofena = **Full Funnel** (o CRM); Curso Educa / Cursa Educa / Uaid = **Curseduca (agora Waid)**; Cláudio / Cloud = **Claude / Claude Code**; Unity20 / Newtwin / N2N = **n8n**; "Ice Tortoise / Ace Tortas" = **IceTortas**; Sandflow = **SendFlow**; "assinal" = **Asana** *(confirmar)*.

---

## Treinamento 259: Liberador de bônus unificado: como liberar, ler o status e criar um bônus novo com o Claude Code
**Fonte:** Fireflies `01M9VFEA4HGQA7Y1YQFF1AR3A8` (Liberador de Bônus Unificado, 16/12/2026, 60 min)
**Corte (âncoras):**
- **Segmento A (o que é e como usar):** de *"Eu marquei essa reunião para eu passar atualizado como é que está a questão do liberador de bônus"* (05:15) → até *"Produto não reconhecido… ou então se reembolsa ou chargeback, ele sai da lista"* (19:57). Pule a explicação longa de webhook × API (11:48–14:20) se quiser enxugar; ela vale como intro opcional de 1 min.
- **Segmento B (bônus novo, testes e regras):** de *"Então, um bônus novo, ele tem até três partes"* (20:00) → até *"publicar a mudança de código no Lovable sem reescrever o histórico do Git"* (36:22). Há uma pausa de espera do Claude (31:43–32:12); corte.
- **Segmento C (opcional, 1 min):** de *"A liberação iniciada para teste… Não chegou"* (56:28) → até *"Envie pela sessão suporte por enquanto"* (57:41): o teste não chegou porque a sessão do WhatsApp estava desconectada.
**Posição:** início e meio da call
**Projeto:** Geral (Mônica, Charles, Jorge, IceTortas e Pri)
**Função:** CS / linha de frente (A) e Ops / automação (B)
**Descrição curta:** Você vai saber liberar um bônus pelo liberador unificado, entender cada status do histórico, investigar quando o aluno não aparece e pedir ao Claude Code um bônus novo.

**Conteúdo / notas**

**O que é**
- É **um app só** para o comercial liberar bônus, de todos os especialistas (Mônica, Charles, Jorge, IceTortas, Pri). Antes havia **um liberador por projeto**, cada um com senha.
- O Produto também libera por ele. Se o comercial não puder, libere você.
- Por trás há um **fluxo do n8n por especialista**: se o bônus tem acesso, libera na **Curseduca**; se é de mensagem, **manda no WhatsApp da aluna**.
- ⚠️ **Não confunda com o `bonus.somosmbc`.** Esse é **outro sistema, ainda em construção**, para liberar **automaticamente** os bônus de **emissão** (ranking de quem compra primeiro). O **liberador** é o do comercial.

**Acesso**
- Não há usuário individual: são **dois códigos**, o da **equipe** e o da **gestão**.
- A **equipe** não vê nem libera os bônus caros: **acompanhamento de 3 meses e mentoria ficam só com a gestão** (bônus que começam assim ficam restritos automaticamente). A equipe libera os mais simples, como cursos mais baratos.
- *(confirmar)* Os dois códigos foram ditos/citados na gravação, mas **não vão neste texto**: peça à Patrícia para colocar na descrição do treinamento no Arsenal, em local restrito.

**Como liberar (Segmento A)**
1. Entre com o código.
2. Escolha o **especialista** na barra de cima.
3. No cartão do bônus, clique em **liberar**.
4. Busque a **aluna**, selecione os **avisos** e **confirme**.
5. Antes de confirmar, **confira especialista, aluna, bônus e número de WhatsApp**.
- No topo há o **histórico** de quem recebeu, e as abas de **webhook** e **configurações**. Dá para ver a **mensagem** que a pessoa vai receber (o comercial costuma perguntar).

**O que cada status significa**
| Status | Significa | O que fazer |
|---|---|---|
| **Enviado** | O fluxo confirmou, sem erro | Nada |
| **Pendente** | O n8n demorou mais de **60 segundos**; costuma ser erro | Confira no **WhatsApp** e no **Chatwoot** se chegou; se não, reenvie |
| **Erro** | Falhou o WhatsApp ou o acesso | Confira **telefone e acesso**, reenvie. **Se repetir, chame o suporte técnico** (Produto) |
| **Processando** | Está liberando o acesso | Aguarde atualizar |
| **Acesso liberado** | Deu tudo certo | Nada |

**A aluna não aparece na lista**
1. Confira se está no **especialista certo** (ex.: você olha o Charles e ela é do Jorge).
2. Busque por **e-mail e por telefone**: o nome pode estar escrito diferente (é o motivo mais comum).
3. Veja a **aba de webhook**: lista as últimas compras que chegaram.
4. Produto **não cadastrado** no sistema: a compra chega e não é reconhecida.
5. Compra que virou **reembolso ou chargeback** sai da lista (chargeback = a pessoa contesta no cartão e o banco devolve).
- ⚠️ Hoje a compra chega por **webhook** da plataforma de pagamento (Full Funnel ou Guru) e os dados **não estão padronizados**. A migração para **API** (consulta direta, sem webhook por produto) está planejada para o próximo ano; quando sair, a aba de webhook some e este passo muda.

**Criar um bônus novo (Segmento B)**
- Um bônus novo tem **até 3 partes**. Criar só em Configurações **não basta**: o cartão aparece, mas **o envio falha**.
  1. **No site/app:** título, ícone (emoji), mensagem e identificador.
  2. **No n8n:** a trilha com o **identificador** do bônus (e o que fazer se o envio der erro).
  3. **Na Curseduca:** o **grupo de acesso** que o bônus libera (cada grupo tem um ID). Se o bônus não tem acesso (só mensagem), esta parte não existe.
- **Tenha em mãos:** especialista, título, descrição curta, ícone, identificador (nome curto, ex.: "pack-marketing"), **quem libera (equipe ou gestão)**, se há acesso na Curseduca e a mensagem. Pode pedir ao Claude uma **sugestão de mensagem** a partir do que você quer destacar.
- **Faça pelo Claude Code, não à mão:** ele altera o app, ajusta o fluxo do n8n, **testa** e sobe. No exemplo da gravação ele fez **49 testes** simulados.
- **Configuração única do Claude Code:** conectores **Lovable**, **n8n** e **GitHub** (conta do time). Duas pegadinhas:
  - ⭐ **Sempre peça ao Claude para codar ele mesmo e só subir no Git**, sem mandar prompt para o Lovable. Se mandar, **gasta os créditos do Lovable** (veja o 110).
  - ⭐ No n8n, o Claude só edita automaticamente os fluxos que **ele criou**. Para mexer em outro, vá em **Configurações → MCP → habilitar fluxos** e autorize o fluxo (o do liberador já está autorizado). Se o fluxo usa **credencial**, abra o n8n e coloque a credencial você mesma. O endereço do servidor MCP do n8n deve ser colado **exatamente**; peça à Patrícia para deixá-lo na descrição.
- **Depois que o Claude terminar:** o app **não publica sozinho**. Publique no Lovable (botão Publicar) e só então o cartão novo aparece.
- **Como testar sem incomodar a aluna:** peça ao Claude para **criar um contato de teste na lista**, envie o bônus para ele e confira: chegou a mensagem com nome e links? o acesso foi liberado? o status ficou **enviado** no histórico? Depois avise o comercial.

**Casos fora do padrão**
- **Onde fica o ID do grupo da Curseduca:** pode ficar no site ou no n8n; o Claude resolve nos dois, não muda nada. No da IceTortas o app já envia o código ao n8n; nos outros o n8n decide.
- **Onde fica o texto da mensagem:** na IceTortas é definido no n8n; nos demais, no site *(a Patrícia não tem certeza de qual é; confirmar)*.
- ⭐ **Bônus de ganhador de sorteio (ex.: Jorge):**
  - Se a pessoa **já tem o curso**, ganha **reembolso**.
  - Se **não tem**, **não libere só o acesso**: crie uma **oferta de R$ 1,00 ou 100% de desconto dentro da Guru** e envie o link pelo botão. Assim ela **compra dentro do fluxo**, recebe a **tag na Full Funnel**, a mensagem de compra aprovada e vira aluna de fato. Quem só ganha acesso **deixa de cair nos fluxos** e a base fica bagunçada.
  - ⚠️ Deixe o **estoque da oferta bem baixo (1 ou 2)**: se o link vazar, mil pessoas comprariam por R$ 1.
- ⚠️ O **primeiro envio de teste não chegou** porque a **sessão do WhatsApp da IceTortas estava desconectada** (Segmento C). Solução do momento: enviar pela **sessão de suporte** (a do Jorge) editando o fluxo. Veja o 33 (sessões do WAHA).

**Regras de fechamento**
- Confira especialista, aluno e bônus antes de confirmar.
- Se der pendente ou erro, **olhe se o WhatsApp está certo antes de reenviar**.
- Bônus novo só aparece na tela **depois de testado**.
- **Nunca apague o endereço de envio (webhook)** nem passe o código para quem é de fora do time.
- Publique a mudança de código **sem reescrever o histórico do Git** (o Claude já faz certo; se algo der errado, ele volta à versão anterior).

⭐ **Fora do treinamento (para a Patrícia):** o pack de marketing para confeiteiras foi criado de exemplo, mas a **entrega ficou pendente** (falta o link). Não é treinamento.

**Conferência com o que já existe**
- **112 (fora de propósito, "reescrever dizendo que agora é plataforma única"):** este 259 **cumpre o que o 112 pedia**. Sugestão: **não publicar o 112 e usar este no lugar**. *(Atualização, aguarda a Patrícia)*
- **251 (liberador unificado e o que o comercial não deve liberar):** a mesma regra (acompanhamento e mentoria só com a gestão) agora vale, e o liberador já existe. **Repetido em parte**; sugestão: fundir o 251 neste.
- **102 (plataforma de bônus: aluno não aparece):** o 102 manda investigar na Full Funnel → n8n → Lovable e cita o **limite de 1.000 alunos** na lista. **Complementa**; quando entrar a API, os passos de **webhook** ficam obsoletos. Dê "Veja também".
- **169 (erro ao enviar bônus: n8n e execuções) e 192 (troca do número de suporte):** **Complementam** (diagnóstico de erro; onde trocar o número).
- ✅ **Conflito com o 170 (bônus de sorteio com cupom de 100% de uso único, Charles):** o 170 manda usar **cupom de 100%** no ACP 360; o 259 diz **oferta de R$ 1,00 ou 100% de desconto na Guru com estoque baixo**. A lógica é a mesma (comprar dentro do fluxo), mas o **mecanismo difere**. **Resolvido pela Patrícia: vale o 259** (oferta de R$ 1 ou 100% de desconto na Guru, estoque baixo). O **170 fica como possivelmente desatualizado** (marcar, não apagar).
- **103 (editar o app pelo Claude Code) e 110 (créditos do Lovable):** **Complementam**; a regra "peça ao Claude para codar, não ao Lovable" está nos dois lados e **não conflita**.
- **39 (hub de recursos e liberador de bônus):** **possivelmente desatualizado** (era do liberador por projeto). Conferir.
- **Dado a confirmar:** código da gestão; onde fica o texto da mensagem; endereço do servidor MCP.

---

## Treinamento 260: Dimensionar chips do SendFlow: host, disparadores, espião e API oficial por lançamento
**Fonte:** Fireflies `01MA10JQFG8HDNX5Y4TE0Y5ECB` (Alinhamento Automações Confê, 17/12/2026, 28 min)
**Corte (âncoras):** de *"Aproveitando aqui o gancho, Gabi, a gente precisa pensar, como vai ter as alunas usando esses chips…"* (06:32) → até *"…deixar para aprovação essas duas APIs"* (27:37). Pule a abertura (00:00–05:55: transição de operação e contexto do Confê) e o papo final (27:40 em diante).
**Posição:** meio da call
**Projeto:** Geral (exemplo: Confê e Cláudia)
**Função:** Ops / automação
**Descrição curta:** Você vai saber quantos chips pedir e para quê (host, disparador, espião e API oficial) ao planejar disparos para muitos grupos.

**Conteúdo / notas**

**Os papéis de cada chip no SendFlow**
- **Host:** o chip que **cria os grupos**. Não dispara nada nem é mexido por ninguém.
- **Disparador:** o chip que **dispara as mensagens** nos grupos (e também troca nome e imagem, quando for o caso). Um chip **cai** de vez em quando; por isso se mantém **backup**.
- **Espião:** o chip que **fica como participante, sem ser admin**, em **todos os grupos de todos os projetos**.
  - ⭐ **Por que não dá para trocar por blacklist:** o admin **não consegue remover golpista nem ver as mensagens dele** (já aconteceu no grupo de alunas da Cláudia: o link de "ganhar dinheiro" só foi visto por quem **não** era admin). O espião vê.
  - Ele também é usado pela automação que **confere se cada grupo recebeu a mensagem** (o processo que antes era manual). Por isso ele **não pode ser usado como disparador**, porque se cair a conferência deixa de valer.
  - ⭐ **A blacklist (anti-spam) do SendFlow é um complemento, não substituta:** cadastre o número suspeito e a ferramenta o **remove automaticamente das campanhas**, sem procurar grupo por grupo. Foi o que funcionou no Natal Gelado.
  - O espião **não precisa de chip aquecido** (basta um número novo, só participante).

**Quantos disparadores**
- Regra adotada (conservadora): **1 disparador para cada 20 grupos**. A conta de partida da Cláudia dá cerca de 25 grupos por chip.
- Cada disparador adicional custa **R$ 79 por mês** *(confirmar)*, então **vale pôr a mais** e distribuir.
- **Cláudia:** 1 host + **no mínimo 4 chips** nos próximos eventos (gestão, mensagem, troca de nome, disparo). Com 3 deu para segurar "no sufoco". Cerca de 30 grupos novos + a base antiga (~100 grupos) rodam com 4 a 5 disparadores.
- **Confê (lançamentos internos de várias mentoras, até 30 grupos em paralelo no cenário extremo):** **1 host dedicado + 2 a 3 disparadores no início**, e **1 disparador a mais para cada 20 grupos**. O **mesmo disparador atende vários lançamentos** (não faz sentido um chip por mentora). Ao fazer o onboarding de cada mentora, anote quantos grupos ela terá e acrescente os chips.
- ⚠️ Evite **dois eventos rodando ao mesmo tempo** no mesmo chip, se der.

**Controle dos chips (para não repetir o problema)**
- A tabela de **qual chip é de qual projeto** estava **desatualizada** e o responsável ia "pela memória". Já aconteceu de **usar um chip da Cláudia em disparo do Jorge**, e o chip caiu.
- **Regra:** toda vez que um chip mudar de função (backup de quem, trocou de projeto), **atualize a planilha/tabela na hora**. Dá para pedir ao Claude para atualizar. Quem opera o SendFlow é o dono dessa atualização.

**API oficial**
- Para o Confê, tenha **pelo menos 2 APIs oficiais aprovadas**: o único problema da API oficial é **qualidade**; se muito disparo derrubar uma, a segunda é o **backup** (ex.: lançamento de uma mentora dia 13 e de outra dia 14).
- ⭐ Use **BM da MBC nova**, **separada da BM da Cláudia**, para que um problema de um projeto não derrube o outro.
- **Todas as APIs oficiais existentes estavam em uso.** Para subir uma nova no **Data Crazy** *(confirmar nome)*, chame quem já fez (o Davi); a ferramenta comporta mais conexões.
- Planejamento: mande **para aprovação o quanto antes** (a aprovação demora) e **aqueça os números** durante o recesso (~15 dias).

**Exemplo fechado da reunião (Confê):** 1 host + 2 disparadores + 1 espião + 2 APIs oficiais = **5 números novos** (um disparador backup da Cláudia foi cedido, e o espião é compartilhado entre os projetos).

⭐ **Fora do treinamento:** a divisão de quem opera Cláudia e Mônica, o número 9964 e as tarefas do ClickUp são **pauta de reunião**, não treinamento.

**Conferência com o que já existe**
- **33 (gerenciar o WAHA: sessões, reconexão e quem cuida de cada chip):** **Complementa**. O 33 é do WAHA; este é do **SendFlow**. Dê "Veja também".
- **106 (disparo em massa: ritmo de envio e quando usar API oficial) e 76 (disparo com a ferramenta de disparo):** **Complementam**. Conferir se o **SendFlow** é a mesma "ferramenta de disparo" do 76; se for, citar.
- **188 (disparador de bônus com API oficial):** **Complementa** (como disparar e criar template).
- **192 (troca do número de suporte):** **Complementa** o "controle dos chips".
- **Não encontrei treinamento anterior** que explique **host, espião e blacklist**: é conteúdo novo.
- **Dado a confirmar:** nome da ferramenta onde se sobe a API oficial ("Data Crazy"); preço de R$ 79/mês por disparador; se o espião da MBC é um chip "ex-Miléia" ou um número novo (a call deixou em aberto).

---

## Treinamento 261: Criar contatos completos no Chatwoot a partir da Curseduca e da Full Funnel (fluxo n8n feito com o Claude)
**Fonte:** Fireflies `01M9XEBH8RDXHN8KQ47Q5MCV52` (título da reunião: "Integração Área de membros >< Plataforma de Pagamento (Atualizado)", 17/12/2026, 60 min). ⚠️ **O título da reunião não bate com o conteúdo:** a Patrícia deixou a integração entre plataformas para outro dia e mostrou **este** fluxo. Use o título deste treinamento, não o da reunião.
**Corte (âncoras), mantendo só o que funcionou:**
- **A (o problema e a ideia):** *"Hoje a gente tem o nosso sistema de envio de mensagens… que é o Chatwoot"* (09:16) → *"…Tem 38 mil contatos"* (22:15); inclui a conversa com o Claude (13:18–18:35).
- **B (credenciais no n8n):** *"E aí eu vou fazer aqui na mão esse processo de credencial"* (28:44) → *"Vou publicar aqui de novo"* (42:40).
- **C (limite de tempo e lotes):** *"Tem que ter cuidado só pra não acontecer aquilo de extrapolar o limite de tempo"* (47:33) → *"Rodou com sucesso"* (54:59).
- **D (replicar):** *"Mas aqui é basicamente aquela coisa, ir ajustando"* (56:55) → *"…vai demorar cinco minutos, dez minutos"* (58:13).
- **Não usar:** 00:00–09:15 (onboarding da Camila e conversa), 24:07–28:43 (suporte automatizado, alunas e prosa) e o final instável (54:59–59:55).
**Posição:** meio da call
**Projeto:** Geral (piloto: IceTortas)
**Função:** Ops / automação
**Descrição curta:** Você vai entender como o Claude monta, no n8n, um fluxo que cria no Chatwoot os contatos das alunas com nome, telefone e e-mail, e as credenciais e cuidados necessários.

**Conteúdo / notas**

⚠️ **Este fluxo foi montado ao vivo e não terminou.** O que está aqui é só o que **funcionou** na gravação. Pendência no fim da call: faltava ativar uma execução ligada à Curseduca e processar os contatos restantes.

**O problema**
- Quando um contato chega ao **suporte no Chatwoot**, ele vem **sem nome, telefone nem e-mail**. A atendente precisa **criar o contato à mão** para chamar a pessoa. É lento e atrapalha o dia a dia.
- Até agora o contato era criado por **webhook da plataforma de pagamento**. Cada produto novo exigia **lembrar de colocar o webhook**; sempre sobrava alguma **brecha** (contatos da IceTortas ficaram errados ou nem foram criados).

**A ideia (escolhida com ajuda do Claude)**
- Todos os contatos e leads já estão na **Full Funnel**, com dados completos.
- ⭐ **Não importe a base inteira** (**38 mil contatos**): pesa e sobrecarrega o Chatwoot. Só **alunas** interessam.
- ⭐ O que define **quem é aluna** é **estar em um grupo da Curseduca** (pegue **todos os grupos**; o fluxo busca a lista de grupos a cada rodada, então grupo novo entra sozinho).
- O fluxo, para cada aluna:
  1. **Lista os membros** dos grupos da Curseduca.
  2. **Busca a pessoa na Full Funnel pelo e-mail** e pega **nome, telefone e tag**.
  3. **Se não achar na Full Funnel**, usa os dados da Curseduca e **marca a origem**.
  4. **Procura o contato no Chatwoot por telefone e por e-mail antes de criar**, para **não duplicar**.
  5. Cria ou atualiza o contato e aplica as **etiquetas**.
- **Primeira execução:** **10 contatos de teste**, depois a base completa, **guardando o que já foi processado**. Depois, **só as alunas novas** (diário, ou de hora em hora).
- Quem não está na Curseduca fica de fora: **quem comprou só a imersão** pode ficar sem contato; a Patrícia notou isso e deixou para decidir.

**Como pedir ao Claude**
- Abra o Claude Code com o **n8n conectado**. Descreva **o problema**, **de onde vêm os dados**, **o que não quer** (todos os contatos) e **qual é o expert piloto** (IceTortas). Ele pergunta o que falta (quais grupos contam, onde está cada ID) e devolve um plano **mais simples** do que o que você tinha pensado.
- Ele **cria o fluxo no n8n sozinho**, mas **pede para você ligar as credenciais**.

**Credenciais (Segmento B)**
- ⭐ **Cada serviço tem sua credencial no n8n.** Para saber qual é a de cada nó, **abra o nó e veja a URL da documentação** (Curseduca, Full Funnel, Chatwoot).
- **Full Funnel:** Configurações → **Integrações privadas** → criar nova integração → marque os acessos (a Patrícia marca todos) → copie o token. No n8n crie uma credencial **de cabeçalho** com o **nome do cabeçalho** que o Claude passar e o **valor com a palavra indicada, um espaço e o token** (se faltar o prefixo, a chamada não entra). *(confirmar o prefixo exato; não lembrado na gravação)*.
- **Chatwoot:** Perfil → Configurações → **token de acesso**. No n8n, credencial de **API token** com o nome e o token que o Claude indicar.
- ⭐ **Use o token da sua própria conta:** tudo o que o fluxo faz aparece como feito por você. Quando a IA transfere uma conversa para o humano, aparece o seu nome (no caso, o da conta usada).
- **Selecione a credencial certa em cada nó** (buscar por e-mail, buscar por telefone, criar contato, gravar etiquetas, listar grupos, membros do grupo) e **publique**.
- Dicas: quando você já tem a credencial, o Claude também pode ligar; quem se perdeu pode criar outra, o erro só custa descobrir e refazer.
- ⚠️ **Não precisa religar credenciais toda vez** que o Claude mexe no fluxo, mesmo que ele peça.
- ⚠️ O Claude chegou a **remover credenciais que eram necessárias** ("não precisa"); se o fluxo der erro, **confira se ele não tirou uma**.
- Segurança: o Claude avisou que há **senhas e tokens em texto puro** em alguns fluxos. Não cole token em chat nem em treinamento; guarde só no n8n.

**Limite de tempo do n8n (Segmento C)**
- ⚠️ Uma execução com **muitos dados estoura o tempo limite** e para no meio ("rodando há muito tempo"). Peça ao Claude: **"pense em algo para não estourarmos o limite"**.
- O Claude dividiu em **rodadas pequenas, uma execução nova depois da outra** (loop).
- ⭐ **Consequência:** o fluxo passou a começar por um **gatilho de webhook**, com **dois fluxos** (um dispara, o outro processa). **Não dá mais para clicar em "executar" direto**; o Claude chama o webhook de teste. Foi por isso que, num momento, "não aparecia execução".
- Esse custo é só **na primeira carga**; depois entram poucas alunas por vez.
- O teste mostrou **45 itens** na primeira consulta, **5 contatos criados**, **5 já existentes**, nome saindo do celular em alguns, **registros duplicados** e **89 restantes**. Ou seja, **ainda precisava de ajuste e mais testes**.

**Replicar (Segmento D)**
- O da IceTortas levou cerca de **1 hora** porque tudo foi descoberto ali. Para **Jorge, Charles e Mônica** a ideia é replicar em **10 a 15 minutos**, só dizendo ao Claude o que fazer.
- Os erros e soluções vão para uma **skill do Claude**, para a próxima vez já ir sem os tropeços.

**Conferência com o que já existe**
- **36–38 (Chatwoot: contas, agentes e configurações) e 119 (reporte diário com o ID do grupo pelo Chatwoot):** **Complementam**; nenhum cria contatos automaticamente.
- **30 (integrar um produto novo com a área de membros):** esse treinamento manda configurar o **webhook por produto**; o 261 é a alternativa **sem webhook por produto** (via grupos da Curseduca). **Resolvido pela Patrícia:** a MBC está **migrando de webhook para API**, então o 261 é o caminho novo e o **30 fica como possivelmente desatualizado** (marcar no 30 que o webhook por produto vale só enquanto a migração não termina; não apagar).
- **25 e 26 (panorama e manutenção das automações no n8n com o Claude):** **Complementam**. Cite o "Veja também".
- **12 (cadastro de alunos em lote no Curseduca):** não repete; é o caminho inverso.
- **Dado a confirmar:** o nome do prefixo do cabeçalho da Full Funnel; "assinal" = Asana?; a transcrição chama a Curseduca de "Curso Educa" e diz que **hoje o nome é Waid** (Patrícia: "a gente ainda não se adaptou"). **Manter "Curseduca" nos textos, como no Arsenal.**
- ⚠️ **Antes de publicar:** o treinamento descreve um fluxo **incompleto**. Sugiro **esperar o fluxo da IceTortas ficar estável** e regravar (a Patrícia disse que fará uma versão "rodando liso" no próximo ano).

---

## Treinamentos derivados (microtreinamentos, além do completo)

Cada reunião continua com **um treinamento completo** (259, 260, 261, acima) e ganha **recortes curtos** para quem só precisa de uma parte. Os recortes reaproveitam o mesmo vídeo e **não repetem texto**: o corpo do completo é a fonte, e cada micro leva só o passo a passo do trecho. A numeração de 262 em diante é provisória.

| Nº | Deriva de | Título | Corte | Função |
|---|---|---|---|---|
| 262 | 261 | Peça ao Claude um fluxo de integração: problema, o que não quer e expert piloto | 13:18–18:35 | Ops |
| 263 | 261 | Credenciais no n8n: criar o token na Full Funnel e no Chatwoot e saber qual nó usa qual | 28:44–39:16 | Ops |
| 264 | 261 | Fluxo do n8n estourou o tempo: peça ao Claude para rodar em lotes (e por que virou webhook) | 47:33–51:50 e 54:15–54:50 | Ops |
| 265 | 259 | Liberador de bônus: o que cada status significa e o que fazer quando a aluna não aparece | 14:22–19:57 | CS |
| 266 | 259 | Criar um bônus novo no liberador com o Claude Code (as 3 partes e como testar) | 20:00–32:12 | Ops |
| 267 | 259 | Configurar o Claude Code uma vez: conectores do Lovable, n8n e GitHub e as duas pegadinhas | 22:07–27:12 | Ops |
| 268 | 259 | Bônus de ganhador de sorteio: por que usar oferta de R$ 1 na Guru em vez de só liberar o acesso | 32:49–34:34 | CS / Ops |
| 269 | 260 | Espião × blacklist no SendFlow: por que o espião é insubstituível | 12:28–16:04 | Ops |
| 270 | 260 | Quantos disparadores pedir: 1 para cada 20 grupos e o exemplo do Confê | 06:32–12:11 | Ops |
| 271 | 260 | API oficial para lançamentos: duas APIs, BM separada e quando pedir aprovação | 18:02–27:37 | Ops |

**Conferência dos derivados:**
- Cada micro é **Repetido em parte** do seu completo. **Não publique os dois sem decidir:** sugiro publicar **o completo e os micros que forem úteis sozinhos**, e no completo colocar "Veja também" apontando para eles. *(decisão da Patrícia)*
- **268** segue a decisão da Patrícia (vale a oferta de R$ 1 / 100% na Guru; o 170 fica desatualizado). Pode ser aprovado.
- **263** e **264** herdam o aviso do 261: o fluxo está **incompleto**. As partes de credencial e de lote funcionaram; podem sair antes do completo.
- **265** tem a mesma dependência do 259: o passo "aba de webhook" some quando entrar a API.
- Nenhum micro tem **dado a confirmar** novo.

---

## Roteiro de edição: cortar a espera e explicar o corte na tela

**Objetivo:** vídeo dinâmico e explicativo. Quem assiste não vê o tempo morto e **sabe o que foi cortado e por quê**.

### Padrão para os três
1. **Corte seco** em: conversa fora do assunto (calor, computador, almoço, prova), "peraí, deixa eu achar", travamento do compartilhamento de tela, repetição de "vocês estão vendo minha tela?".
2. **Espera do Claude (rodando, testando, lendo):** **acelere 4× a 8×** e ponha a legenda *"Claude trabalhando… (cerca de X min na gravação)"*. Se não houver nada na tela que valha ver, corte e deixe só a legenda.
3. **Erro e tentativa que não fecha:** não deixe no vídeo. Se for o aprendizado (erro de credencial, limite de tempo), **mantenha o erro curto** (5 a 10 s) com a legenda *"Deu erro. O que fazer:"* e mostre a correção.
4. **Legendas na tela** (canto inferior, fonte grande, sempre estas quatro):
   - ⏩ *"Aceleramos: o Claude levou ~N min aqui"*
   - ✂️ *"Cortamos: [motivo em 3 a 6 palavras]"* (ex.: *"conversa fora do tema"*, *"travou o compartilhamento"*)
   - ⚠️ *"Atenção:"* + a pegadinha (as mesmas do texto)
   - 📌 *"Passo 3 de 5"* nas sequências
5. **Capítulos** (barra lateral ou cartão de 2 s): **Problema → Ideia → Configuração → Teste → O que deu errado → Próximo passo.**
6. **Zoom/destaque** no clique importante (botão "liberar", campo do token, nome do nó) e **dedo na tela**, quando o compartilhamento estiver pequeno.
7. **Sem som de fundo**; fale só o essencial. Se faltar contexto no corte, **narração curta de 1 frase** no lugar do silêncio.
8. **Privacidade:** desfoque **nomes de alunas** no histórico, e **silencie e esconda** código de acesso, senha e token (ditos em voz alta em ~15:16 e 25:13–25:28 do 259; telas de credencial no 261). **Não mostre a tela do e-mail do administrador digitado.** **Desfoque também a lista de sessões do Claude** (barra lateral com os nomes das conversas), que aparece em todos os trechos em que o Claude Code está aberto (259 e 261, principalmente). Use um desfoque fixo na lateral, para não depender de achar cada quadro.

### 259: Liberador (60 min na reunião)
Meta: **~16 min** para o completo (A+B), ~1 min para o C.
- ✂️ Corte **00:00–05:14** (espera, calor, conversa).
- 🟢 Mantenha **05:15–11:14** (o que é e a diferença do `bonus.somosmbc`). Legenda *"liberador × bonus.somosmbc: não confunda"*.
- ⏩ **11:48–14:20** (explicação de webhook × API): deixe em 1 min, com o desenho do fluxo na tela; cortar o "receita de bolo" (12:19–12:40).
- 🟢 **14:22–19:57** (status e aluna que não aparece). Coloque a **tabela de status** na tela quando ela explicar (18:01–18:39).
- ✂️ **22:07–22:33 e 27:16–28:41** (reabrir o Claude, travou o compartilhamento).
- ⏩ **31:43–32:12** (esperando o Claude): 8×, legenda *"Claude gerando o bônus (2 a 3 min)"*.
- ⏩ **36:35–39:12** (Claude testando; só conversa): reduzir a **15 s**, legenda *"Claude testando: 49 testes simulados, ~5 min"*; mostrar o **resumo do que ele escreveu** (44:37–45:38) em vez do tempo de espera.
- ✂️ **39:20–44:30** (IA do suporte da Mônica, agenda, prova, salário): **fora do treinamento**. Se quiser, vira outro vídeo.
- ✂️ **46:19–47:35** (créditos, Meta, política de privacidade): fora.
- 🟢 **47:40–48:30** e **53:25–54:56** (publicar no Lovable e o cartão que não aparecia): mantenha, com a legenda *"Atenção: o app não publica sozinho"*.
- ✂️ **49:15–52:12** (conversa do fim do ano): fora.
- 🟢 **56:28–57:41** (Segmento C): mantenha, legenda *"Teste não chegou: sessão do WhatsApp desconectada"*.

### 260: Chips do SendFlow (28 min)
Meta: **~14 min**. A reunião é densa; o ganho está em **deixar a tela do SendFlow e fazer um quadro resumo**.
- ✂️ **00:00–06:31** (abertura e contexto). Troque por **narração de 1 frase** ou cartão de 2 s: *"Contexto: o Confê vai ter lançamentos internos de várias mentoras."*
- 🟢 **06:32–12:11**: mostre a **tela de hosts e disparadores** (07:17–09:08) e **grave por cima uma tabela** "papel × quantos × exemplo" (host, disparador, espião, API). Corte o trecho em que o Davi **renomeia** chips (07:36–08:13) ou deixe em 5 s.
- 🟢 **12:28–16:04** (espião × blacklist): cartão *"Espião = participante, sem admin, em todos os grupos"*.
- 🟢 **16:11–18:00** (planilha desatualizada): cartão *"Atualize na hora que o chip mudar de função"*.
- 🟢 **18:02–24:30** (API oficial e BM): o miolo é conversa de **qual número usar**; **corte 21:19–25:04** (qual chip é de quem) e deixe só o **resumo do 25:56–26:33** com uma lista na tela *"1 host + 2 disparadores + 1 espião + 2 APIs = 5 números"*.
- ✂️ **27:38–28:05** (despedida).

### 261: Contatos no Chatwoot (60 min)
Meta: **~15 min** para o completo; os micros 263 e 264 são os mais assistíveis.
- ✂️ **00:00–09:15** (onboarding da Camila e conversa).
- 🟢 **09:16–13:18**: o problema. Mostrar um **contato do Chatwoot sem nome** (se houver print) e legenda *"Problema: contato chega vazio"*.
- ⏩ **13:18–18:35** (conversa com o Claude): mostre o **plano** que ele devolve (17:12–18:35) e **corte as esperas** (15:44–16:55: 8×, *"Claude lendo o projeto"*).
- ✂️ **18:57–21:09** e **21:09–21:56** (conversa sobre computador, prova, "link da Cláudia"): fora.
- ✂️ **24:07–28:43** (suporte automático, alunas): fora.
- 🟢 **28:44–39:16** (credenciais): **o miolo do 263**. Legenda por tela: *"1. Criar integração na Full Funnel"*, *"2. Token do Chatwoot"*, *"3. Associar em cada nó"*, e **esconda os tokens**.
- ⏩ **36:00–37:42** (esperando o Claude) e **43:30–45:07** (Claude abrindo o navegador): 8×, legenda *"Claude testando no navegador"*.
- ⚠️ **45:15–46:40** (erro porque ele tirou credenciais): mantenha 15 s com *"Deu erro: o Claude removeu uma credencial que era necessária"*.
- 🟢 **47:33–51:50** (limite de tempo e lotes): **o miolo do 264**. Cartão *"Muitos dados = estoura o tempo. Peça: 'pense em algo para não estourarmos o limite'."*
- ⏩ **51:50–54:15** (carregando): 8×.
- 🟢 **54:15–54:50** (por que sumiu o botão de executar): mantenha, legenda *"Agora é por webhook: dois fluxos"*.
- 🟢 **57:06–58:13** (replicar em 10 a 15 min): fecha o vídeo.
- ✂️ **58:40–59:55** (tentando de novo; encerramento solto).
- 📌 Fechar com cartão: *"Este fluxo ainda estava em teste na gravação. Veja o 261 completo quando estiver estável."*

### Observação sobre o vídeo
O Fireflies guarda o vídeo da reunião, mas o link é **assinado e temporário**. Para editar, **baixe manualmente** (ou diga que posso baixar) e **não** envie o link a nenhum servidor local. Os cortes acima são só roteiro; eu não editei nenhum vídeo.

---

## Fechamento do lote
- **Saíram:** 259, 260, 261.
- **Não renderam (de propósito):** Validação e Pendências do Catálogo e Onboarding e Automação Operacional (você tirou); dailies, mentorias, monitoria, rodada de networking e reuniões de Confê com mentoras. O 2º "Liberador de Bônus Unificado" (16/12 14h17) é depuração (credencial, servidor offline); **não ensina**.
- **Conflitos:** nenhum aberto. (1) **170 × 259** resolvido: vale o 259, e o 170 fica possivelmente desatualizado; (2) ~~30 × 261~~ resolvido: webhook → API é a direção; o 30 vira "possivelmente desatualizado".
- **Atualizações:** 259 substitui o **112**, absorve o **251**, deixa o **39** e a aba de webhook do **102** possivelmente obsoletos quando a API entrar.
- **Dados a confirmar:** código da gestão do liberador; prefixo do cabeçalho da Full Funnel; "Data Crazy"; R$ 79/disparador; onde fica o texto da mensagem do bônus.
- **Cuidados de edição:** não mostrar tokens, códigos de acesso nem senhas que aparecem em tela e foram ditos em voz alta (**Liberador, 15:16 e 25:13–25:28**, e telas de credenciais da Full Funnel/Chatwoot no 261); o vídeo do 259 mostra o histórico com **nomes de alunas**, desfocar.
- **Vídeo:** o Fireflies tem o vídeo (`video.mp4`, link assinado temporário). Antes de cortar, a Patrícia precisa baixar manualmente (ou autorizar baixar) e ver se o Fireflies guarda; a URL assinada não deve ser enviada a servidor local.
