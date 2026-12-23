# -*- coding: utf-8 -*-
# Profesorul virtual, varianta detaliată: desen nou (cap, corp, tablă) + comportament (meniu, întrebări, reacții)
import re, sys
PAGE = sys.argv[1]
s = open(PAGE, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a)); s = s.replace(a, b)

SK, SK2, HAIR, INK, NAVY, NAVY2, TIE = "#F2C9A0", "#E3B58C", "#3A2E2A", "#1B2028", "#24456B", "#1A3352", "#BF4800"
HEAD = f'''<rect x="241" y="136" width="18" height="18" rx="6" fill="{SK2}"/>
<circle cx="216" cy="114" r="6.5" fill="{SK}"/><circle cx="284" cy="114" r="6.5" fill="{SK}"/><path d="M214 112q3 2 1 6M286 112q-3 2-1 6" fill="none" stroke="{SK2}" stroke-width="1.6" stroke-linecap="round"/>
<ellipse cx="250" cy="110" rx="33" ry="35" fill="{SK}"/>
<path d="M226 136 Q250 150 274 136 Q262 146 250 146 Q238 146 226 136Z" fill="{SK2}" opacity=".55"/>
<circle cx="230" cy="125" r="5.5" fill="#F0A58C" opacity=".45"/><circle cx="270" cy="125" r="5.5" fill="#F0A58C" opacity=".45"/>
<path d="M215 108 Q211 66 250 66 Q289 66 285 110 Q280 92 268 86 Q254 92 236 86 Q222 90 215 108Z" fill="{HAIR}"/>
<path d="M232 76 Q246 70 262 75M226 84 Q232 78 240 77" fill="none" stroke="#5E4A42" stroke-width="2" stroke-linecap="round"/>
<g class="brow" fill="none" stroke="{HAIR}" stroke-width="3" stroke-linecap="round"><path d="M229 99 Q237 95 245 98"/><path d="M255 98 Q263 95 271 99"/></g>
<g><circle cx="238" cy="112" r="10" fill="#fff" opacity=".55"/><circle cx="262" cy="112" r="10" fill="#fff" opacity=".55"/></g>
<g class="eyes"><g class="pupils"><circle cx="238" cy="112" r="3.3" fill="{INK}"/><circle cx="262" cy="112" r="3.3" fill="{INK}"/><circle cx="239.2" cy="110.8" r="1" fill="#fff"/><circle cx="263.2" cy="110.8" r="1" fill="#fff"/></g></g>
<g fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"><circle cx="238" cy="112" r="10"/><circle cx="262" cy="112" r="10"/><path d="M248 111q2-2 4 0M228 110l-10-1M272 110l10-1"/></g>
<path d="M231 106q3-3 6-3" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".9"/>
<path d="M250 117q-3 7 1.5 8" fill="none" stroke="#D29E76" stroke-width="2" stroke-linecap="round"/>
<path class="smile" d="M240 131 Q250 139 260 131" fill="none" stroke="#7A3B2E" stroke-width="3" stroke-linecap="round"/>
<ellipse class="talk" cx="250" cy="133" rx="7" ry="5" fill="#7A3B2E"/>
<g class="grin"><path d="M238 129 Q250 145 262 129Z" fill="#7A3B2E"/><path d="M241 130.5 Q250 134 259 130.5 L258 129.5 L242 129.5Z" fill="#fff"/></g>
<circle class="wowm" cx="250" cy="134" r="4.5" fill="#7A3B2E"/>'''

def torso(x0, x1, y0, y1, rx):
    """sacou cu revere, cămașă, cravată, nasturi, buzunar cu pix"""
    cx = (x0 + x1) / 2; w = x1 - x0; k = w / 90
    return f'''<rect x="{x0}" y="{y0}" width="{w}" height="{y1-y0}" rx="{rx}" fill="{NAVY}"/>
<path d="M{cx-14*k} {y0+1} L{cx} {y0+38*k} L{cx+14*k} {y0+1}Z" fill="#fff"/>
<path d="M{cx-4*k} {y0+6*k} h{8*k} l{3*k} {26*k} l{-7*k} {9*k} l{-7*k} {-9*k}Z" fill="{TIE}"/><path d="M{cx-4.5*k} {y0+5*k} h{9*k} l{-1.5*k} {6*k} h{-6*k}Z" fill="#9A3A00"/>
<path d="M{cx-14*k} {y0+1} L{cx} {y0+38*k} L{cx-12*k} {y0+48*k} L{cx-24*k} {y0+10*k}Z" fill="{NAVY2}"/><path d="M{cx+14*k} {y0+1} L{cx} {y0+38*k} L{cx+12*k} {y0+48*k} L{cx+24*k} {y0+10*k}Z" fill="{NAVY2}"/>
<circle cx="{cx}" cy="{y0+62*k}" r="{2.6*k}" fill="{NAVY2}"/><circle cx="{cx}" cy="{y0+82*k}" r="{2.6*k}" fill="{NAVY2}"/>
<path d="M{cx+16*k} {y0+56*k} h{15*k}" stroke="{NAVY2}" stroke-width="{2.2*k}" stroke-linecap="round"/><path d="M{cx+26*k} {y0+56*k} v{-9*k}" stroke="#F5C542" stroke-width="{2.4*k}" stroke-linecap="round"/>'''

AVATAR_IN = HEAD
HERO = f'''<svg class="prof" viewBox="0 0 320 300" role="img" aria-label="Profesorul de matematică rezolvă un calcul la tablă">
<rect x="4" y="30" width="196" height="136" rx="10" fill="#8A6A45"/><rect x="4" y="30" width="196" height="136" rx="10" fill="none" stroke="#6E5334" stroke-width="2"/>
<rect x="13" y="39" width="178" height="118" rx="5" fill="#24503F"/><path d="M20 46h164" stroke="#fff" stroke-width="1" opacity=".08"/>
<path d="M150 140q14-6 30-2" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".07"/>
<text id="tabla" x="102" y="90" text-anchor="middle" fill="#F4F2EC" font-size="22" font-weight="600">2³ · 2⁴</text>
<text id="tabla2" x="102" y="126" text-anchor="middle" fill="#FFE08A" font-size="24" font-weight="700">= 2⁷ = 128</text>
<rect x="40" y="164" width="124" height="7" rx="3" fill="#6E5334"/><rect x="58" y="159" width="18" height="5" rx="2" fill="#F4F2EC"/><rect x="82" y="159" width="12" height="5" rx="2" fill="#FFE08A"/><rect x="128" y="155" width="26" height="9" rx="2" fill="#5A6270"/><rect x="128" y="155" width="26" height="3" rx="1.5" fill="#8A6A45"/>
<g class="bob">
<g><path d="M286 178 L296 236" stroke="{NAVY}" stroke-width="18" stroke-linecap="round"/><circle cx="297" cy="242" r="8" fill="{SK}"/><rect x="280" y="236" width="30" height="38" rx="3" fill="{TIE}"/><rect x="284" y="240" width="22" height="3" rx="1.5" fill="#fff" opacity=".7"/><path d="M280 236v38" stroke="#9A3A00" stroke-width="3"/></g>
{torso(205, 295, 150, 320, 32)}
<g class="arm"><path d="M214 176 L182 146" stroke="{NAVY}" stroke-width="18" stroke-linecap="round"/><path d="M190 153l-7-7" stroke="#fff" stroke-width="18" stroke-linecap="butt" opacity=".9"/><circle cx="180" cy="144" r="8.5" fill="{SK}"/><path d="M180 144 L134 110" stroke="#C9A36B" stroke-width="4" stroke-linecap="round"/><circle cx="134" cy="110" r="2.6" fill="#F4F2EC"/></g>
{HEAD}
</g>
</svg>'''
WALK = f'''<svg viewBox="196 60 108 250" aria-hidden="true">
<g class="leg l1"><path d="M240 222 L240 286" stroke="#2B313B" stroke-width="13" stroke-linecap="round"/><path d="M224 296q0-8 12-8h8q5 0 5 8Z" fill="{INK}"/></g>
<g class="leg l2"><path d="M260 222 L260 286" stroke="#2B313B" stroke-width="13" stroke-linecap="round"/><path d="M251 296q0-8 5-8h8q12 0 12 8Z" fill="{INK}"/></g>
<g class="hand h1"><path d="M226 160 L214 208" stroke="{NAVY}" stroke-width="13" stroke-linecap="round"/><circle cx="213" cy="212" r="7" fill="{SK}"/></g>
{torso(222, 278, 146, 234, 20)}
<rect x="222" y="218" width="56" height="5" fill="{INK}" opacity=".5"/>
<g class="hand h2"><path d="M274 160 L286 208" stroke="{NAVY}" stroke-width="13" stroke-linecap="round"/><path d="M281 204q6-9 12 0" fill="none" stroke="#6E3E12" stroke-width="3"/><rect x="274" y="203" width="26" height="26" rx="4" fill="#9A5B1E"/><rect x="274" y="211" width="26" height="3" fill="#6E3E12"/><rect x="284" y="209" width="6" height="7" rx="1.5" fill="#F5C542"/></g>
{HEAD}
</svg>'''

# --- desenele
s, n = re.subn(r'(<svg class="avatar" viewBox=")[^"]*(" aria-hidden="true">).*?(</svg>)', lambda m: m.group(1) + "206 64 88 88" + m.group(2) + AVATAR_IN + m.group(3), s, flags=re.S); assert n >= 18, n
s, n = re.subn(r'<svg class="prof".*?</svg>', lambda m: HERO, s, flags=re.S); assert n == 1
s, n = re.subn(r'(<button type="button" class="wfig"[^>]*>)\s*<svg.*?</svg>', lambda m: '<button type="button" class="wfig" id="wfig" aria-label="Profesorul de matematică. Apasă ca să-ți dea un sfat sau o întrebare.">\n' + WALK, s, flags=re.S); assert n == 1
rep('<div class="wb" id="wb" role="status"></div>', '<div class="wb" id="wb" role="group" aria-label="Profesorul" aria-live="polite"></div>')

# --- stilul
CSS = '''<style id="prof2">
.grin,.wowm,.talk{display:none;transform-box:fill-box;transform-origin:center}
.talking .smile,.happy .smile,.wow .smile{display:none}
.talking .talk{display:block;animation:talk .32s ease-in-out infinite alternate}
.happy .talk,.wow .talk{display:none}
.happy .grin{display:block}
.wow .wowm{display:block}
.brow{transition:transform .25s}
.talking .brow{animation:brow 1.4s ease-in-out infinite alternate}
.wow .brow{transform:translateY(-4px)}
.happy .brow{transform:translateY(-2px)}
.pupils{transition:transform .12s linear}
@keyframes brow{from{transform:translateY(0)}to{transform:translateY(-2.5px)}}
#tabla,#tabla2{font-family:var(--font);transition:opacity .35s}
.avatar{background:var(--accent-soft);box-shadow:0 0 0 1px var(--border)}
.walker{width:84px}
.h1{transform-origin:226px 160px}.h2{transform-origin:274px 160px}
.waving .h1{animation:wave .45s ease-in-out infinite alternate}
.happy .wfig svg{animation:hopjoy .42s ease-in-out 3}
@keyframes wave{from{transform:rotate(128deg)}to{transform:rotate(158deg)}}
@keyframes hopjoy{50%{translate:0 -12px}}
.wb{width:250px;margin-left:-125px;padding:12px 14px;text-align:left}
.wb.on{pointer-events:auto}
.wb p{margin:0}
.wb .q{font-weight:600;font-size:15px}
.wb .acts{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}
.wb button{font:inherit;font-size:14px;min-height:38px;padding:0 14px;border-radius:980px;border:1px solid var(--accent);background:transparent;color:var(--accent);cursor:pointer}
.wb button:hover,.wb button.main{background:var(--blue,#0071e3);border-color:var(--blue,#0071e3);color:#fff}
.wb .opt{min-width:56px;font-size:16px;font-weight:600}
.wb .sc{margin-top:8px;font-size:12px;color:var(--muted)}
@media (max-width:520px){.walker{width:64px}.wb{width:230px;margin-left:-115px}}
@media (prefers-reduced-motion: reduce){.talking .brow,.waving .h1,.happy .wfig svg{animation:none}.pupils,.brow{transition:none}}
</style>
'''
s = re.sub(r'<style id="prof2">.*?</style>\n', '', s, flags=re.S)
i = s.index('</head>'); s = s[:i] + CSS + s[i:]

# --- tabla: problema, apoi rezolvarea
a = s.index("  // tabla: calculele se schimba pe rand"); b = s.index("  // Vladimir scrie rezolvarea")
s = s[:a] + '''  // tabla: profesorul scrie intai calculul, apoi rezultatul
  var tabla=document.getElementById('tabla'),tabla2=document.getElementById('tabla2'),ci=0;
  var calc=[['2³ · 2⁴','= 2⁷ = 128'],['5⁹ : 5⁷','= 5² = 25'],['(3²)³','= 3⁶ = 729'],['3⁴ și 4³','81 > 64'],['7⁰ + 7¹','= 1 + 7 = 8'],['47 : 5','= 9 rest 2'],['5 + 2 · 3²','= 5 + 18 = 23']];
  var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(tabla&&tabla2&&!still){setInterval(function(){
    tabla.style.opacity=0;tabla2.style.opacity=0;
    setTimeout(function(){ci=(ci+1)%calc.length;tabla.textContent=calc[ci][0];tabla2.textContent=calc[ci][1];tabla.style.opacity=1;},400);
    setTimeout(function(){tabla2.style.opacity=1;},1700);
  },4600);}

''' + s[b:]

# --- Vladimir anunta cand a terminat
rep("row.classList.remove('writing');row.classList.add('solved');", "row.classList.remove('writing');row.classList.add('solved');\n      row.dispatchEvent(new CustomEvent('vsolved',{bubbles:true}));")

# --- profesorul care se plimba: sfaturi dupa context, meniu, intrebari, reactii
a = s.index("  // profesorul se plimba pe marginea de jos a ecranului"); b = s.index("  // profesorul citeste explicatia cu voce tare")
WJS = r'''  // profesorul se plimba pe marginea de jos a ecranului: da sfaturi dupa ce citesti, pune intrebari, reactioneaza
  (function(){
    var w=document.getElementById('walker'),wb=document.getElementById('wb'),fig=document.getElementById('wfig');
    if(!w)return;
    var tips=['Rezolvă întâi pe caiet, apoi verifică răspunsul.','Nu te grăbi. Citește problema de două ori.','Ai greșit? Foarte bine, acum știi unde să fii atent.','Întâi puterile, apoi înmulțirile și împărțirile, la final adunările și scăderile.','Aceeași bază: la înmulțire aduni exponenții, la împărțire îi scazi.','Orice număr diferit de zero, ridicat la puterea 0, este 1.','La comparări, caută aceeași bază sau același exponent.','Ultima cifră a puterilor se repetă. Scrie primele patru și vezi regula.','Verifică împărțirea: împărțitor × cât + rest.','Restul este mereu mai mic decât împărțitorul.'];
    var praise=['Vladimir a terminat. Ție ți-a dat la fel?','Gata rezolvarea! Compară rând cu rând cu caietul tău.','Bravo, Vladimir! Tu unde ai ajuns?','Dacă ți-a dat altfel, caută primul rând unde diferă.'];
    var x=12,dir=1,ti=0,pi=0,stopUntil=0,nextStop=0,last=0,off=false,speed=46,menu=false,streak=0,asked=0,good=0,moodT=null,solveN=0;
    var SUP='⁰¹²³⁴⁵⁶⁷⁸⁹';
    function sp(n){return String(n).split('').map(function(c){return SUP[+c];}).join('');}
    function rnd(a,b){return a+Math.floor(Math.random()*(b-a+1));}
    w.hidden=false;
    function maxX(){return Math.max(12,document.documentElement.clientWidth-w.offsetWidth-12);}
    function place(){
      w.style.transform='translateX('+x+'px)';
      var half=wb.offsetWidth/2,c=x+w.offsetWidth/2,vw=document.documentElement.clientWidth,sh=0;
      if(c-half<8)sh=8-(c-half);else if(c+half>vw-8)sh=vw-8-(c+half);
      wb.style.marginLeft=(-half+sh)+'px';
    }
    function mood(m,ms){
      clearTimeout(moodT);
      w.classList.remove('talking','happy','wow','waving');
      if(m)w.classList.add(m);
      if(ms)moodT=setTimeout(function(){w.classList.remove(m);if(wb.classList.contains('on'))w.classList.add('talking');},ms);
    }
    function show(html,m,ms){
      wb.innerHTML=html;wb.classList.add('on');w.classList.remove('walking');
      mood(m||'talking',m&&m!=='talking'?1500:0);
      stopUntil=ms?performance.now()+ms:Infinity;place();
    }
    function esc(t){var d=document.createElement('p');d.textContent=t;return d.outerHTML;}
    function say(t,m){menu=false;show(esc(t),m,Math.min(11000,3200+t.length*55));}
    function go(){
      menu=false;wb.classList.remove('on');mood('');stopUntil=0;
      if(!still)w.classList.add('walking');
      nextStop=performance.now()+8000+Math.random()*6000;
    }
    // ce citeste copilul acum: subiectul sau lectia din mijlocul ecranului
    function context(){
      var mid=innerHeight/2,best=null;
      [].slice.call(document.querySelectorAll('.lesson[open]')).forEach(function(l){
        var r=l.getBoundingClientRect();if(r.top<mid&&r.bottom>mid)best=l;
      });
      if(!best)return null;
      var hit=null;
      [].slice.call(best.querySelectorAll('.subj')).forEach(function(sj){
        var r=sj.getBoundingClientRect();if(r.top<mid&&r.bottom>mid)hit=sj;
      });
      if(hit){var h=hit.querySelector('.hint');if(h)return h.textContent.replace(/^Ideea:\s*/,'Aici: ');}
      var c=best.querySelector('.check');
      if(c&&!hit)return c.textContent.replace(/^Întrebarea de verificare\.\s*/,'Te întreb: ');
      return null;
    }
    var lastCtx='';
    function tip(){
      var c=context();
      if(c&&c!==lastCtx){lastCtx=c;say(c);}
      else{say(tips[ti]);ti=(ti+1)%tips.length;}
    }
    // intrebari scurte despre puteri
    function quiz(){
      var k=rnd(1,7),q,ok,opts,why,a,b,c;
      if(k===1){a=rnd(2,5);b=rnd(2,a===2?6:3);ok=Math.pow(a,b);q='Cât face '+a+sp(b)+'?';opts=[ok,a*b,ok+a];why=a+sp(b)+' înseamnă '+a+' înmulțit cu el însuși de '+b+' ori, nu '+a+' · '+b+'.';}
      else if(k===2){a=rnd(2,7);b=rnd(3,6);c=rnd(2,5);if(b+c===b*c)c++;ok=b+c;q=a+sp(b)+' · '+a+sp(c)+' = '+a+' la puterea…';opts=[ok,b*c,Math.abs(b-c)||1];why='Aceeași bază, la înmulțire: exponenții se adună.';}
      else if(k===3){a=rnd(2,7);c=rnd(2,5);b=c+rnd(2,6);ok=b-c;q=a+sp(b)+' : '+a+sp(c)+' = '+a+' la puterea…';opts=[ok,b+c,b*c];why='Aceeași bază, la împărțire: exponenții se scad.';}
      else if(k===4){a=rnd(2,5);b=rnd(2,5);c=rnd(3,6);if(b+c===b*c)c++;ok=b*c;q='('+a+sp(b)+')'+sp(c)+' = '+a+' la puterea…';opts=[ok,b+c,ok+b];why='Putere ridicată la altă putere: exponenții se înmulțesc.';}
      else if(k===5){a=rnd(2,99);ok=1;q='Cât face '+a+sp(0)+'?';opts=[1,0,a];why='Orice număr diferit de zero, la puterea 0, este 1.';}
      else if(k===6){var L=[[5,rnd(2,90),5,'Orice putere a lui 5 se termină în 5.'],[6,rnd(2,90),6,'Orice putere a lui 6 se termină în 6.'],[4,2*rnd(2,40),6,'4 la exponent par se termină în 6.'],[9,2*rnd(2,40),1,'9 la exponent par se termină în 1.'],[2,4*rnd(2,20),6,'La 2 se repetă 2, 4, 8, 6. Exponentul se împarte exact la 4.']][rnd(0,4)];
        ok=L[2];q='Ultima cifră a lui '+L[0]+sp(L[1])+'?';opts=[ok,L[0],ok===1?9:(ok===6&&L[0]!==4?4:(L[0]===5?0:4))];if(opts[1]===ok)opts[1]=0;why=L[3];}
      else{var P=[[2,5,5,2],[3,4,4,3],[2,6,6,2],[2,3,3,2],[5,3,3,5]][rnd(0,4)],u=Math.pow(P[0],P[1]),v=Math.pow(P[2],P[3]),s1=P[0]+sp(P[1]),s2=P[2]+sp(P[3]);
        ok=u>v?s1:s2;q='Care e mai mare: '+s1+' sau '+s2+'?';opts=[s1,s2,'egale'];why=s1+' = '+u+', iar '+s2+' = '+v+'.';}
      var seen={},list=[];opts.forEach(function(o){if(!seen[o]){seen[o]=1;list.push(o);}});
      while(list.length<3){var e=(typeof ok==='number'?ok+list.length+1:'nu știu');if(!seen[e]){seen[e]=1;list.push(e);}}
      list.sort(function(){return Math.random()-.5;});
      menu=true;
      show('<p class="q">'+q+'</p><div class="acts">'+list.map(function(o){return '<button type="button" class="opt" data-a="'+o+'">'+o+'</button>';}).join('')+'</div>','talking');
      wb.querySelectorAll('.opt').forEach(function(bt){bt.addEventListener('click',function(){
        asked++;var right=String(ok)===bt.getAttribute('data-a');
        if(right){good++;streak++;}else streak=0;
        var head=right?(streak>=3?'Corect! '+streak+' la rând!':'Corect!'):'Nu chiar. Răspunsul este '+ok+'.';
        show('<p class="q">'+head+'</p><p>'+why+'</p><div class="acts"><button type="button" class="main" data-k="quiz">Încă una</button><button type="button" data-k="x">Gata</button></div><p class="sc">Scor: '+good+' din '+asked+'</p>',right?'happy':'wow');
        wire();
      });});
    }
    function wire(){
      wb.querySelectorAll('[data-k]').forEach(function(bt){bt.addEventListener('click',function(){
        var k=bt.getAttribute('data-k');
        if(k==='quiz')quiz();
        else if(k==='tip')tip();
        else if(k==='teste'){go();var t=document.getElementById('teste');if(t)t.scrollIntoView();}
        else go();
      });});
    }
    function openMenu(){
      menu=true;
      show('<p class="q">Cu ce te ajut?</p><div class="acts"><button type="button" class="main" data-k="quiz">Întreabă-mă</button><button type="button" data-k="tip">Un sfat</button><button type="button" data-k="teste">La teste</button><button type="button" data-k="x">Gata</button></div>','waving');
      w.classList.add('waving');clearTimeout(moodT);moodT=setTimeout(function(){w.classList.remove('waving');w.classList.add('talking');},1400);
      wire();
    }
    fig.addEventListener('click',function(){if(menu)go();else openMenu();});
    // reactii la ce se intampla pe pagina
    document.addEventListener('toggle',function(e){
      var d=e.target;if(off||menu||!d.open||!d.classList)return;
      if(d.classList.contains('solve')){solveN++;if(solveN===1||solveN%4===0)say('Stai puțin! Ai încercat întâi singur, pe caiet?','wow');}
      else if(d.classList.contains('lesson')){
        var t=d.querySelector('.t');t=t?t.textContent:'';
        if(/^test-/.test(d.id))say(t+'. Ia caietul și pornește ceasul: ai 50 de minute.','waving');
        else say('Citește întâi explicația, apoi exemplul. Exercițiile la urmă.');
      }
    },true);
    document.addEventListener('vsolved',function(){
      if(off||menu)return;
      say(praise[pi],'happy');pi=(pi+1)%praise.length;
    });
    // ochii urmaresc cursorul sau degetul
    var heads=[{el:w.querySelector('.pupils'),box:fig,flip:true},{el:document.querySelector('.prof .pupils'),box:document.querySelector('.prof')}];
    function look(e){
      heads.forEach(function(h){
        if(!h.el||!h.box)return;
        var r=h.box.getBoundingClientRect();if(!r.width)return;
        var dx=e.clientX-(r.left+r.width*(h.flip?.5:.78)),dy=e.clientY-(r.top+r.height*(h.flip?.22:.37)),d=Math.sqrt(dx*dx+dy*dy)||1,k=Math.min(1,d/160)*2.6;
        var fx=dx/d*k;if(h.flip&&w.classList.contains('back'))fx=-fx;
        h.el.style.transform='translate('+fx.toFixed(2)+'px,'+(dy/d*k).toFixed(2)+'px)';
      });
    }
    if(!still)window.addEventListener('pointermove',look,{passive:true});
    if(still){x=maxX();place();}
    else{
      requestAnimationFrame(function tick(now){
        if(off)return;
        if(!last){last=now;go();}
        var dt=Math.min(64,now-last);last=now;
        if(stopUntil){if(now>=stopUntil)go();}
        else{
          x+=dir*speed*dt/1000;
          var m=maxX();
          if(x>=m){x=m;dir=-1;w.classList.add('back');}
          else if(x<=12){x=12;dir=1;w.classList.remove('back');}
          if(now>=nextStop)tip();
          place();
        }
        requestAnimationFrame(tick);
      });
    }
    document.getElementById('wx').addEventListener('click',function(){off=true;w.hidden=true;});
    window.addEventListener('resize',function(){x=Math.min(x,maxX());place();});
  })();

'''
s = s[:a] + WJS + s[b:]
open(PAGE, "w", encoding="utf-8").write(s)

# generatorul de teste foloseste acelasi avatar
for g in sys.argv[2:]:
    t = open(g, encoding="utf-8").read()
    t, n = re.subn(r"AVATAR = '''.*?'''", lambda m: "AVATAR = '''<svg class=\"avatar\" viewBox=\"206 64 88 88\" aria-hidden=\"true\">" + AVATAR_IN + "</svg>'''", t, flags=re.S); assert n == 1
    open(g, "w", encoding="utf-8").write(t)
print("ok")
