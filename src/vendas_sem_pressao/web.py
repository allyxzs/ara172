"""UI: dashboard escuro âmbar, vidro, neon âmbar. Herói = funil ético;
cenários de objeção em pílulas e avaliação da resposta ao lado."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 172 — Vendas sem Pressão</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:#fef3c7;
background:radial-gradient(900px 500px at 88% -10%,#713f12 0,transparent 60%),
radial-gradient(700px 520px at -10% 112%,#451a03 0,transparent 55%),#170e02;min-height:100vh}
header{max-width:1180px;margin:0 auto;padding:28px 20px 8px;display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
h1{margin:0;font-size:30px}h1 span{color:#fbbf24}.sub{color:#fcd34d;margin:4px 0 0}
nav{display:flex;gap:8px}nav a{color:#fde68a;text-decoration:none;border:1px solid #f59e0b55;
padding:8px 16px;border-radius:999px;background:#ffffff10;backdrop-filter:blur(8px)}
main{max-width:1180px;margin:0 auto;padding:16px 20px 44px;display:grid;grid-template-columns:.9fr 1.1fr;gap:18px}
@media(max-width:880px){main{grid-template-columns:1fr}}
.vidro{background:linear-gradient(160deg,#ffffff14,#ffffff06);border:1px solid #f59e0b33;
border-radius:24px;padding:22px;backdrop-filter:blur(14px);box-shadow:0 18px 40px #0008}
.funil{display:grid;justify-items:center;gap:8px;margin-top:8px}
.etapa{height:64px;border-radius:14px;display:flex;align-items:center;justify-content:space-between;
padding:0 20px;color:#1c1002;font-weight:700;transition:width .5s}
.etapa small{font-weight:600}
.pilulas{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}
.pilulas button{background:#ffffff10;color:#fde68a;border:1px solid #f59e0b55;border-radius:999px;
padding:8px 15px;cursor:pointer;font:inherit}
.pilulas button.ativo{background:#f59e0b;color:#1c1002;font-weight:700}
textarea{width:100%;min-height:110px;background:#120a01bb;color:#fffbeb;border:1px solid #f59e0b44;
border-radius:14px;padding:12px;font:inherit}
label{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#fbbf24}
.grande{font-size:72px;font-weight:800;color:#fbbf24;text-shadow:0 0 30px #f59e0b77;line-height:1}
.alerta{color:#fca5a5}.comp{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:14px}
.comp div{border:1px solid #f59e0b2a;border-radius:14px;padding:10px;text-align:center;background:#ffffff08}
.comp b{display:block;font-size:24px;color:#fcd34d}
</style></head><body>
<header><div><h1>ARA 172 · <span>Vendas sem Pressão</span></h1>
<p class="sub">escuta, valor e objeções com ética · 127.0.0.1:1720 · tudo local</p></div>
<nav><a href="#funil">Funil ético</a><a href="#cenario">Cenários</a></nav></header>
<main>
<section class="vidro" id="funil"><h2>Funil ético</h2>
<p style="color:#fcd34d">Conversão sem insistência: poucos toques por pessoa, saída fácil sempre.</p>
<div class="funil" id="etapas"></div><div id="alertasFunil"></div></section>
<section class="vidro" id="cenario"><h2>Treinar resposta a objeção</h2>
<div class="pilulas" id="cenarios"></div>
<p id="objecao" style="font-size:19px"></p>
<label>Sua resposta consultiva</label>
<textarea id="resposta"></textarea>
<div style="display:flex;gap:20px;align-items:center;margin-top:16px">
<div class="grande" id="nota">–</div><div><b id="nivel"></b><div id="dicas"></div></div></div>
<div class="comp" id="componentes"></div><div id="alertas"></div></section>
</main>
<script>
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let dados=null,atual=0;
const cores=['#f59e0b','#f59e0bcc','#f59e0b99','#fbbf24'];
async function carregar(){
 dados=await (await fetch('/api/demo')).json();
 const max=Math.max(...dados.funil.etapas.map(e=>e.pessoas));
 $('etapas').innerHTML=dados.funil.etapas.map((e,i)=>
  '<div class="etapa" style="width:'+(38+62*e.pessoas/max)+'%;background:'+cores[i%4]+'">'+
  '<span>'+esc(e.etapa)+'</span><small>'+e.pessoas+' pessoas'+
  (e.conversao_da_anterior!=null?' · '+e.conversao_da_anterior+'%':'')+
  ' · '+e.toques_por_pessoa+' toques/pessoa</small></div>').join('');
 $('alertasFunil').innerHTML=dados.funil.alertas.map(a=>'<p class="alerta">⚠ '+esc(a)+'</p>').join('');
 $('cenarios').innerHTML=dados.respostas.map((r,i)=>
  '<button data-i="'+i+'">'+esc(r.categoria)+'</button>').join('');
 document.querySelectorAll('#cenarios button').forEach(b=>b.onclick=()=>escolher(+b.dataset.i));
 escolher(0);
}
const respostasBoas=[
 'Entendo, faz sentido olhar o preço com calma. Posso perguntar: o que pesa mais, o valor total ou o retorno? Quem usa economiza cerca de 5 horas por semana. Posso te mostrar os números em 15 minutos, sem compromisso?',
 'Entendo, seu tempo é curto. O que tomaria menos tempo para você: uma demonstração de 15 minutos ou testar sozinho por 7 dias?',
 'Faz sentido manter o que funciona. O que você mais valoriza nele hoje? Se um dia quiser comparar o resultado lado a lado, posso te mandar um teste gratuito.',
 'Boa pergunta — esse risco é real. Por isso o próximo passo é testar com duas pessoas por 7 dias e medir o resultado antes de decidir.'];
function escolher(i){
 atual=i;
 document.querySelectorAll('#cenarios button').forEach((b,j)=>b.classList.toggle('ativo',j===i));
 $('objecao').textContent='“'+dados.respostas[i].objecao+'”';
 $('resposta').value=respostasBoas[i];
 avaliar();
}
async function avaliar(){
 const corpo={respostas:[{objecao:dados.respostas[atual].objecao,resposta:$('resposta').value}],funil:[]};
 const r=await fetch('/api/analisar',{method:'POST',headers:{'Content-Type':'application/json'},
  body:JSON.stringify(corpo)});
 const d=await r.json();
 if(d.erro){$('nivel').textContent='⚠ '+d.erro;return}
 const x=d.respostas[0];
 $('nota').textContent=x.nota;$('nivel').textContent=x.nivel+' · objeção de '+x.categoria;
 $('dicas').innerHTML=x.dicas.map(t=>'<p>💡 '+esc(t)+'</p>').join('');
 $('alertas').innerHTML=x.alertas.map(t=>'<p class="alerta">⚠ '+esc(t)+'</p>').join('');
 $('componentes').innerHTML=Object.entries(x.componentes).map(([k,v])=>
  '<div><b>'+v+'</b>'+esc(k.replace('_',' '))+'</div>').join('');
}
$('resposta').addEventListener('input',avaliar);
carregar();
</script></body></html>
"""
