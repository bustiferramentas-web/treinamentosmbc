p='review/index.html'
s=open(p,encoding='utf8').read()
def rep(a,b):
    global s
    assert a in s, a[:50]
    s=s.replace(a,b,1)
rep('.review{margin-top:26px','.conf{margin:0 0 18px;border:1px solid var(--line);border-radius:10px;padding:12px 14px}.conf .ci{margin:8px 0 0;font-size:14px;line-height:1.5}.ctag{display:inline-block;font:600 11px var(--font-head);text-transform:uppercase;letter-spacing:.05em;padding:2px 7px;border-radius:99px;background:var(--soft);margin-right:6px}.ctag.dup,.ctag.conflito,.ctag.erro{background:#fde7d3;color:#7a3300}.ctag.atualiza{background:#e1ecff;color:#0b3a8a}.cgo{background:none;border:0;color:var(--accent);text-decoration:underline;cursor:pointer;font:inherit;padding:0}.warnmark{color:#b45309;margin-left:6px}\n.review{margin-top:26px')
rep('<option value="sem">Sem vídeo</option></select>','<option value="sem">Sem vídeo</option></select>\n      <select id="fConf" aria-label="Conferência"><option value="">Conferência: todos</option><option value="com">Com alerta de conferência</option><option value="grave">Só repetidos, conflitos e dados a confirmar</option></select>')
rep("if(fv==='com'&&!o.video)return false;","var fc=$('fConf').value;if(fc==='com'&&!(o.conf&&o.conf.length))return false;if(fc==='grave'&&!(o.conf||[]).some(function(c){return c.tipo!=='compl'}))return false;\n      if(fv==='com'&&!o.video)return false;")
rep("(o.video?'':' · sem vídeo')+'</span></span>","(o.video?'':' · sem vídeo')+((o.conf&&o.conf.some(function(c){return c.tipo!=='compl'}))?'<span class=\"warnmark\" title=\"Tem alerta de conferência\">⚠</span>':'')+'</span></span>")
rep("'<h3>Conteúdo / notas</h3>","confBox(o)+'<h3>Conteúdo / notas</h3>")
rep("  function render(){renderCounts()","""  var CL={dup:'Repetido',atualiza:'Atualização',conflito:'Possível conflito',erro:'Dado a confirmar',compl:'Complementa'};
  function confBox(o){
    if(!o.conf||!o.conf.length)return '';
    return '<div class="conf"><h3 style="margin:0">Conferência</h3>'+o.conf.map(function(c){return '<div class="ci"><span class="ctag '+c.tipo+'">'+CL[c.tipo]+'</span>Treinamento <button class="cgo" data-go="'+c.com+'">'+c.com+'</button> ('+esc(c.tit)+'). '+esc(c.txt)+'</div>'}).join('')+'</div>';
  }
  function render(){renderCounts()""")
rep("    $('back').onclick=function(){document.body.classList.remove('show-detail')};","    $('back').onclick=function(){document.body.classList.remove('show-detail')};\n    Array.prototype.forEach.call(el.querySelectorAll('.cgo'),function(b){b.onclick=function(){select(parseInt(b.getAttribute('data-go'),10),true)}});")
open(p,'w',encoding='utf8').write(s)
print('ok')
