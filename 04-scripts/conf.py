import json
d=json.load(open('review/treinos.json',encoding='utf8'))
by={o['num']:o for o in d}
R=[
(51,193,'atualiza','O 193 (set/2026) mostra o fluxo novo: o briefing já gera o prompt pronto e o envio ao aluno é um botão. Podem estar obsoletos no 51: baixar o PDF do RespondeApp e rodar a skill de prompt. Confirmar com a Patrícia antes de aprovar.'),
(52,193,'atualiza','O 193 (set/2026) troca o passo de entrega: botão "Enviar para o aluno" no lugar do atalho /site no Chatwoot. O restante do 52 (V0, revisão, domínio, rodada de alterações) segue valendo.'),
(51,52,'compl','O 52 continua o 51 (mesma call): um depende do outro. Se for criar o treinamento único, funda os dois.'),
(96,189,'conflito','O 96 (ago) diz que quem comprou pela TMB não pode cancelar. O 189 (set) diz que a Pós pode cancelar pagando multa. A regra mudou: o 96 pode estar desatualizado ou valer só para a Ordem. Conferir antes de subir.'),
(189,190,'compl','O 190 (21–22/09) fecha o 189: documento de destrato, pagamento por Pix ou link e cancelamento das parcelas. Vale juntar os dois em uma aula só.'),
(189,230,'compl','O 230 é exceção (aluna que não é advogada); a regra geral continua no 189/190.'),
(116,189,'compl','O 116 (ago) traz o termo de adesão e a reversão nos primeiros 7 dias; o 189 aplica depois dos 7 dias. Complementares.'),
(76,106,'compl','O 106 (ago) acrescenta o ritmo de envio e quando usar a API oficial ao passo a passo do 76. Considerar fundir em uma aula.'),
(65,248,'conflito','O 65 manda procurar a contabilidade e dizer que é da "Busti"; o 248 manda falar com a Ju. Confirmar quem resolve nota fiscal hoje e se o nome "Busti" ainda vale.'),
(53,79,'compl','Casos diferentes do mesmo tema (progresso). O 53 ensina a ver a tela do aluno; o 79 é a causa de dois e-mails.'),
(79,167,'dup','O 167 (set) generaliza o 79: compra com um e-mail e acesso em outro. Boa parte do 79 está contida no 167. Considerar manter só o 167 ou fundir.'),
(145,174,'atualiza','O 145 (ago) propõe dois números ou API oficial; o 174 (set) é o plano que foi aplicado. Revisar se o 145 ainda é o plano vigente.'),
(174,192,'compl','O 192 (set) ensina onde trocar o número de suporte; complementa o 174.'),
(118,120,'conflito','O 118 fala em relatório às 19h; o 120 diz que o horário final ficou 18h, a pedido do comercial. O 118 traz uma arquitetura que não foi escolhida: pouco valor como aula.'),
(119,120,'compl','Partes 2 e 3 da mesma sequência (reporte diário). Considerar uma aula só.'),
(213,214,'compl','O 214 resume as dores do 213 em pilares. Considerar uma aula só, com o mapa dor → pilar.'),
(216,235,'erro','O 216 tem números de preço confusos na transcrição (12x R$ 299, 12x R$ 197, R$ 1.997 à vista, R$ 7.685). Confirmar na Guru antes de aprovar. O 235 traz os bônus e o que sai da formação.'),
(68,229,'dup','O 229 (set) repete a regra do 68 (jul): marcar a área de membros e ligar o grupo de acesso ao produto. O 68 é mais completo; o 229 pode ser descartado ou fundido.'),
(71,207,'dup','O 207 (set) repete o passo "Ctrl+A, limpe e cole o HTML" do 71 (jul). O 71 é mais completo, com teste e onde ver os envios. O 207 pode ser descartado.'),
(107,133,'atualiza','O 133 (ago) usa o disparador com CSV para a Curseduca; o 107 é o fluxo semi-manual com planilha e Canva. Se o processo mudou, o 107 está desatualizado.'),
(129,195,'dup','Os dois ensinam a liberar acesso a um aluno na Curseduca. O 195 (set) é o mais recente. Conferir se o 129 acrescenta algo.'),
(85,87,'compl','Série do desafio de prospecção (85 a 89). Considerar uma trilha única.'),
(180,181,'compl','Mesma call da live da Glay: pipeline e CRM. Considerar uma aula só.'),
]
for o in d: o['conf']=[]
for a,b,t,txt in R:
    for x,y in ((a,b),(b,a)):
        by[x]['conf'].append({'com':y,'tipo':t,'txt':txt,'tit':by[y]['titulo']})
json.dump(d,open('review/treinos.json','w',encoding='utf8'),ensure_ascii=False)
json.dump([{'a':a,'b':b,'tipo':t,'txt':x} for a,b,t,x in R],open('conferencia.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
print(sum(1 for o in d if o['conf']),'com alerta')
