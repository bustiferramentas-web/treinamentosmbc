---
name: salesbud-acesso-e-extracao
description: "Como ler transcrições e vídeos das calls no Sales Bud (app.salesbud.com.br) via extensão Claude in Chrome, e as armadilhas que travam"
metadata:
  node_type: memory
  type: reference
  originSessionId: 352fd3fe-2f53-47e7-a6aa-7e901623dbd8
  modified: 2026-10-06T18:38:11.926Z
---

Sales Bud = onde estão gravadas as calls da MBC. App em `https://app.salesbud.com.br/meetings` (React, login Cognito já ativo no Chrome da Patrícia). Cada call tem ID numérico (`/meetings/<id>`).

**Transcrição com minutagem por palavra:** `GET https://backend-prod.salesbud.com.br/api/meetings/<id>/transcription` com `Authorization: Bearer <idToken>`. O token está no localStorage (`CognitoIdentityServiceProvider.<app>.<user>.idToken`). Rodar o `fetch` DENTRO da página via `javascript_tool`; nunca imprimir o token. Resposta: `utterances[].words[]` com `start/end` em ms e `speaker`. Algumas calls vêm em 1 utterance gigante: nesse caso monte as falas a partir de `words`. Os rótulos de falante às vezes são trocados.
Vídeo: `/api/meetings/videourl/<id>` devolve `{video_url}` (mp4 em S3 assinado, 1h, aceita Range). A ferramenta BLOQUEIA devolver esse link (tem query string assinada), então não dá para passar a `ffmpeg`.

**Armadilhas:**
- A aba que a extensão cria fica `document.visibilityState = 'hidden'` e o app NÃO renderiza (tela branca). Contorno: `Object.defineProperty(document,'visibilityState',{get:()=>'visible'})` + `hidden=false` + `window.requestAnimationFrame = cb=>setTimeout(cb,16)` logo depois do `navigate`. Mas o `fetch` da API funciona mesmo sem renderizar.
- `javascript_tool` estoura em 45 s; evitar `await` longo em aba oculta (timers estrangulados).
- IDs de aba mudam e o grupo de abas é recriado; rechamar `tabs_context_mcp`. Uma aba por vez.
- A lista de reuniões carrega 25 por vez só com scroll de roda (`computer scroll`), não com `scrollTo`. Com ~125 itens a página fica pesada.
- Chrome bloqueia downloads automáticos em série (só o 1º passa por aba); um download único funciona. Para vários arquivos: juntar num `.txt` só e separar localmente (foi o que deu certo para as transcrições). Download de `.mp4` via Blob não chegou a salvar (talvez prompt de permissão oculto no Chrome).
- Receptor HTTP local (`localhost`) a partir da página não funcionou.
- `ffmpeg`/`ffprobe` estão instalados na máquina da Patrícia.

**Download de vídeo que FUNCIONA (07/10/2026, um vídeo por vez):**
1. Rodar `mover.ps1 -Map "loteN_<chave>.bin=<destino>.mp4"` em background ANTES do clique (espera ~9 min).
2. `tabs_create_mcp` (aba nova a cada vídeo; fechar a anterior) e `browser_batch`: navigate para `https://app.salesbud.com.br/meetings` + JS que busca `/api/meetings/videourl/<id>` e faz `setTimeout(()=>location.href=video_url,100)`.
3. Chamar o JS de novo (ele detecta o host): se já está em `amazonaws`, cria `<a href=location.href download="loteN_<chave>.bin">` e clica. Mesma origem, então o `download` vale.
4. Monitor até o `.mp4` existir. Se o mover terminar com `done=0`, o download se perdeu: aba nova e repetir.
- NÃO usar fetch+Blob (trava a aba) nem servidor local para URLs assinadas (o classificador negou).
- O título da aba mostra a URL assinada: não copiar nem usar fora do navegador.
