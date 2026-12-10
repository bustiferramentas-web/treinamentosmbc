with t114 as (insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais) values ($q$Plataforma de bônus de outro projeto: token da Curseduca, sessão do WAHA e IDs dos grupos$q$,$q$Você vai saber quais dados do Curseduca e do WAHA precisam ser ligados ao fluxo de bônus de um projeto novo.$q$,$q$- Pegar o token da Curseduca:
  1. Entre na Curseduca do projeto (aqui, a da Mônica).
  2. Vá em Minha conta → credenciais API.
  3. Escolha o administrador que será usado e copie o token de acesso.
- Sessão do WAHA: o fluxo precisa saber por qual sessão enviar. Entre no WAHA, faça o login e use a sessão do projeto (a da Mônica é a "Caixa MC").
- Fluxo de cadastro (segundo workflow): o webhook recebe da Full Funnel (por isso a automação de compra aprovada precisa apontar para ele) e envia para o Lovable. O Lovable gera o URL do webhook; é só pedir o link a ele.
- Atenção: IDs dos grupos: o fluxo precisa do ID do grupo de acesso de cada produto na Curseduca para conseguir liberar: sem o ID certo, não libera. Os IDs são os números do grupo. A Patrícia deixou isso para a "parte dois".
- Pendente na call: a Patrícia não tinha créditos no Lovable, no Claude e em outros lugares, e fez tudo "na garra".$q$,$q$https://drive.google.com/file/d/1t-SO8z-7xYPL6QpwzryJ7m1reCaJWX8g/preview$q$,$q$https://drive.google.com/file/d/1t-SO8z-7xYPL6QpwzryJ7m1reCaJWX8g/preview$q$,0,'video','4min','[]'::jsonb) returning id),
a114 as (insert into conteudo_areas(tipo,conteudo_id,area_id) select 'treinamento',id,'62ef54d6-1fa7-412a-b79b-aaaf49e2545d' from t114),
p114 as (insert into conteudo_projetos(tipo,conteudo_id,projeto_id) select 'treinamento',id,'be12ce39-c6a5-4131-8045-deca65046075' from t114),
t115 as (insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais) values ($q$Importar os fluxos de bônus no n8n e ligar na automação de compra aprovada da Full Funnel$q$,$q$Você vai saber importar os dois fluxos no n8n e plugar o webhook na automação de compra aprovada da Full Funnel.$q$,$q$- Importar os fluxos:
  1. No n8n, entre no projeto do cliente (aqui, a Mônica).
  2. Criar workflow → Importar e suba o JSON do liberador de bônus.
  3. Atenção: Confira os IDs dos grupos: neste JSON o grupo estava em branco/zero, e o combo também. Troque pelo ID certo do Curseduca.
  4. Crie outro workflow e importe o de cadastro do Full Funnel para a nova aplicação.
- Ligar na Full Funnel:
  1. Copie o link do webhook do n8n e cole na automação de compra aprovada da Full Funnel.
  2. No gestor de automações novo, "compra aprovada" se chama "setup". A Patrícia descobriu abrindo a primeira automação: é a primeira que se faz.
  3. Como o webhook estava com problema, ela colocou no fim da automação, para não travar o resto.
  4. O curso prático tem produto na Guru e na PagTrust: abra as duas automações e faça nas duas.
- Atenção: Falta o link do Lovable: o webhook do n8n que envia para o Lovable precisa da URL do projeto no Lovable, que ainda não existia. Cole depois que o app for publicado. O link do n8n já pode ser colado na Full Funnel.
- A Patrícia reclama que o gestor de automações novo "cria muitas pastas" e que o nome "setup" confunde.$q$,$q$https://drive.google.com/file/d/16ooCaeDgIFEeiIpoK0tluwebGKssLjh-/preview$q$,$q$https://drive.google.com/file/d/16ooCaeDgIFEeiIpoK0tluwebGKssLjh-/preview$q$,0,'video','8min','[]'::jsonb) returning id),
a115 as (insert into conteudo_areas(tipo,conteudo_id,area_id) select 'treinamento',id,'62ef54d6-1fa7-412a-b79b-aaaf49e2545d' from t115),
p115 as (insert into conteudo_projetos(tipo,conteudo_id,projeto_id) select 'treinamento',id,'be12ce39-c6a5-4131-8045-deca65046075' from t115),
t116 as (insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais) values ($q$Cancelamento nos primeiros 7 dias: oferta de reversão, termo de adesão e checagem do onboarding$q$,$q$Você vai saber a oferta para reverter um pedido de cancelamento até 7 dias e o que mudou com o termo de adesão da Ordem.$q$,$q$- Playbook de reversão (julho): em todo pedido com menos de 7 dias, tente reverter oferecendo 6 meses de acesso extra à plataforma, mais uma mentoria quando o aluno chegar ao nível Ouro. Vale para Ordem e Pós. Houve alunos revertidos; a equipe não mediu isso.
- O que entra em agosto:
  - Termo de adesão na plataforma: a Ordem não tinha, e isso dificultava contestar chargeback (a contestação pede o termo aceito). Com o termo por escrito, também há respaldo para cancelamentos depois de 7 dias.
  - Medir os pedidos de reembolso, não só os cancelados: se foi repetido e os motivos.
- A situação (Daily 10/08): o termo da Ordem estava com o jurídico. A Ordem começou em abril/maio e, até então, não havia cancelamento; o termo da Pós já existia. Houve um chargeback perdido, porque não havia termo. Quem comprou há mais de 7 dias não pode cancelar sem garantia; foram cancelados dois (um em junho e um em julho), porque não havia base para negar.
- Caso da Mariana: o último aluno disse que só continuaria se ela garantisse que daqui 3 meses, se ainda se sentisse assim, poderia cancelar. Ela concordou, porque era a única forma de ele não cancelar na hora. (A Patrícia não comentou se isso vira regra: confirme.)
- Cheque o onboarding: quando o aluno está perdido, veja com a Eduarda se foi feito o onboarding dele. O comercial faz uma reunião mostrando a plataforma e onde ficam as coisas; quem não participa fica perdido. Se não foi feito, faça. Deixe um lembrete no ClickUp para o mês seguinte e, para engajar, mande-o para um desafio do Ouro.$q$,$q$https://drive.google.com/file/d/1FBy0yGv_HWhh6hoyfZgRq-1Htb-JA6Sf/preview$q$,$q$https://drive.google.com/file/d/1FBy0yGv_HWhh6hoyfZgRq-1Htb-JA6Sf/preview$q$,0,'video','4min','[]'::jsonb) returning id),
a116 as (insert into conteudo_areas(tipo,conteudo_id,area_id) select 'treinamento',id,'62ef54d6-1fa7-412a-b79b-aaaf49e2545d' from t116),
p116 as (insert into conteudo_projetos(tipo,conteudo_id,projeto_id) select 'treinamento',id,'2f4128ac-c9df-4ab9-882b-02d0c818602b' from t116),
t119 as (insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais) values ($q$Reporte diário: criar o grupo, pegar o ID pelo Chatwoot e importar os dois fluxos no n8n$q$,$q$Você vai saber preparar o grupo, a planilha e importar os fluxos do reporte no n8n, ligando cada sessão do WAHA ao webhook.$q$,$q$1. Crie o grupo do relatório no WhatsApp.
2. Pegue o ID do grupo pelo Chatwoot: o Chatwoot replica o que vem do WAHA. Mande uma mensagem "teste" no grupo e ela aparece no Chatwoot com o identificador. (Esse é o "nome estranho" que também aparece no Full Funnel.) A Patrícia não sabe um caminho melhor pelo próprio WhatsApp.
3. Atenção: É preciso um chip dentro do grupo para o fluxo conseguir enviar. Ela usou o próprio por enquanto; depois troca por outro.
4. Crie a planilha e cole o link completo para o Claude: ele extrai o ID da planilha pelo link.
5. Peça ao Claude a planilha completa (ele entrega com as três abas) e baixe os dois fluxos do n8n.
6. No n8n, importe os dois arquivos. O mapeamento sai certinho; não precisa fazer login de novo se as contas já estão conectadas. Salve e publique.
7. Passo que o Claude não avisou: em cada sessão do WAHA (por exemplo, a de cada consultor), vá em configurações → webhook, cole o webhook do n8n e marque o evento "mensagens". Faça isso em todas as sessões. Só assim as mensagens chegam ao fluxo.
- Uma das sessões (do comercial) estava pausada porque o chip caiu: o volume de contatos no comercial é muito alto (bases de mais de 3 mil leads por consultor).$q$,$q$https://drive.google.com/file/d/1vZC3srSDxoj3IHK6QAWV727INskSfzrv/preview$q$,$q$https://drive.google.com/file/d/1vZC3srSDxoj3IHK6QAWV727INskSfzrv/preview$q$,0,'video','7min','[]'::jsonb) returning id),
a119 as (insert into conteudo_areas(tipo,conteudo_id,area_id) select 'treinamento',id,'62ef54d6-1fa7-412a-b79b-aaaf49e2545d' from t119),
t121 as (insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais) values ($q$Conversa do Claude cheia: peça uma skill com tudo o que foi feito e continue em outro chat$q$,$q$Você vai saber o que fazer quando a conversa com o Claude fica pesada e começa a travar.$q$,$q$1. Digite barra (/) e escolha a skill de criar skill (skill creator).
2. Peça: "quero uma skill para saber tudo o que tem nessa conversa."
3. Use essa skill em outro chat: ele já sabe o que foi feito.
- Motivo: conversas longas travam; a skill guarda o histórico em forma enxuta. Serve também para passar o contexto a outra pessoa (a Patrícia mandou a conversa ao Breno para ele continuar ajustando).$q$,$q$https://drive.google.com/file/d/1_H3TkjcR8VcPaSEtKTAtkKWYzqCDOXl6/preview$q$,$q$https://drive.google.com/file/d/1_H3TkjcR8VcPaSEtKTAtkKWYzqCDOXl6/preview$q$,0,'video','1min','[]'::jsonb) returning id),
a121 as (insert into conteudo_areas(tipo,conteudo_id,area_id) select 'treinamento',id,'62ef54d6-1fa7-412a-b79b-aaaf49e2545d' from t121),
t123 as (insert into treinamentos(titulo,descricao,conteudo_md,video_url,video_embed_url,ordem,tipo,duracao,materiais) values ($q$Aluno não recebe o e-mail de acesso: mostre o print, confira o endereço e a caixa e passe o link direto$q$,$q$Você vai saber o que fazer quando a aluna jura que não recebeu o e-mail com o link de acesso.$q$,$q$- O caso: a aluna comprou a turma 12 da Mônica e deveria receber o link para criar o acesso. Foram vários envios e nada. A Leia passou o link direto, mas a aluna continuou perguntando se o e-mail foi digitado errado.
- O que fazer (Patrícia):
  1. Mande um print mostrando que o e-mail cadastrado está certo.
  2. Peça para ela verificar se aquele é mesmo o e-mail dela (por exemplo, se não é um endereço antigo, como um hotmail).
  3. Peça para conferir se a caixa de entrada não está cheia (ou no spam).
  4. Finalize com o link direto.$q$,$q$https://drive.google.com/file/d/1naV_r7yM24vjdFru6RrLCafan6qxk8nR/preview$q$,$q$https://drive.google.com/file/d/1naV_r7yM24vjdFru6RrLCafan6qxk8nR/preview$q$,0,'video','1min','[]'::jsonb) returning id),
a123 as (insert into conteudo_areas(tipo,conteudo_id,area_id) select 'treinamento',id,'62ef54d6-1fa7-412a-b79b-aaaf49e2545d' from t123)
select (select count(*) from treinamentos) total