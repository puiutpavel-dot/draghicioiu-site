# -*- coding: utf-8 -*-
import re, sys, html
PAGE = sys.argv[1]
SUPMAP = str.maketrans("0123456789nx+", "⁰¹²³⁴⁵⁶⁷⁸⁹ⁿˣ⁺")

def H(s):
    """enunț -> HTML: ^{..} devine <sup>, ~ab~ devine număr cu bară deasupra"""
    s = html.escape(s, quote=False)
    while True:
        n = re.sub(r"\^\{([^{}]*)\}", r"<sup>\1</sup>", s)
        if n == s: break
        s = n
    s = re.sub(r"_\{([^{}]*)\}", r"<sub>\1</sub>", s)
    return re.sub(r"~(\w+)~", r'<span class="ov">\1</span>', s)

def U(s):
    """rând de caiet -> text simplu cu exponenți Unicode"""
    s = html.escape(s, quote=False)
    s = re.sub(r"\^\{([^{}]*)\}", r"<sup>\1</sup>", s)
    assert "^" not in s and "{" not in s, s
    return s

AVATAR = '''<svg class="avatar" viewBox="206 64 88 88" aria-hidden="true"><rect x="241" y="136" width="18" height="18" rx="6" fill="#E3B58C"/>
<circle cx="216" cy="114" r="6.5" fill="#F2C9A0"/><circle cx="284" cy="114" r="6.5" fill="#F2C9A0"/><path d="M214 112q3 2 1 6M286 112q-3 2-1 6" fill="none" stroke="#E3B58C" stroke-width="1.6" stroke-linecap="round"/>
<ellipse cx="250" cy="110" rx="33" ry="35" fill="#F2C9A0"/>
<path d="M226 136 Q250 150 274 136 Q262 146 250 146 Q238 146 226 136Z" fill="#E3B58C" opacity=".55"/>
<circle cx="230" cy="125" r="5.5" fill="#F0A58C" opacity=".45"/><circle cx="270" cy="125" r="5.5" fill="#F0A58C" opacity=".45"/>
<path d="M215 108 Q211 66 250 66 Q289 66 285 110 Q280 92 268 86 Q254 92 236 86 Q222 90 215 108Z" fill="#3A2E2A"/>
<path d="M232 76 Q246 70 262 75M226 84 Q232 78 240 77" fill="none" stroke="#5E4A42" stroke-width="2" stroke-linecap="round"/>
<g class="brow" fill="none" stroke="#3A2E2A" stroke-width="3" stroke-linecap="round"><path d="M229 99 Q237 95 245 98"/><path d="M255 98 Q263 95 271 99"/></g>
<g><circle cx="238" cy="112" r="10" fill="#fff" opacity=".55"/><circle cx="262" cy="112" r="10" fill="#fff" opacity=".55"/></g>
<g class="eyes"><g class="pupils"><circle cx="238" cy="112" r="3.3" fill="#1B2028"/><circle cx="262" cy="112" r="3.3" fill="#1B2028"/><circle cx="239.2" cy="110.8" r="1" fill="#fff"/><circle cx="263.2" cy="110.8" r="1" fill="#fff"/></g></g>
<g fill="none" stroke="#1B2028" stroke-width="2.5" stroke-linecap="round"><circle cx="238" cy="112" r="10"/><circle cx="262" cy="112" r="10"/><path d="M248 111q2-2 4 0M228 110l-10-1M272 110l10-1"/></g>
<path d="M231 106q3-3 6-3" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".9"/>
<path d="M250 117q-3 7 1.5 8" fill="none" stroke="#D29E76" stroke-width="2" stroke-linecap="round"/>
<path class="smile" d="M240 131 Q250 139 260 131" fill="none" stroke="#7A3B2E" stroke-width="3" stroke-linecap="round"/>
<ellipse class="talk" cx="250" cy="133" rx="7" ry="5" fill="#7A3B2E"/>
<g class="grin"><path d="M238 129 Q250 145 262 129Z" fill="#7A3B2E"/><path d="M241 130.5 Q250 134 259 130.5 L258 129.5 L242 129.5Z" fill="#fff"/></g>
<circle class="wowm" cx="250" cy="134" r="4.5" fill="#7A3B2E"/></svg>'''

def nb(lines, label):
    return ('<div class="nb-row"><div class="stud-box"><img class="stud" src="vladimir.jpg" alt="" width="64" height="64" loading="lazy" decoding="async"><span>Vladimir</span></div>'
            '<div class="nb-wrap"><div class="nb-tag">Vladimir Drăghicioiu · clasa a V-a</div>'
            f'<div class="nb" aria-label="{label}">' + "".join(f"<div>{U(l)}</div>" for l in lines) +
            '</div></div></div><button type="button" class="replay" hidden>↻ Arată din nou</button>')

def solve(lines, label):
    return f'<details class="solve"><summary>Vezi cum rezolvă Vladimir</summary>{nb(lines, label)}</details>'

def prof(title, text):
    return (f'<div class="prof-row">{AVATAR}<div class="bubble"><h4>{title}</h4><p class="expl">{H(text)}</p>'
            '<button type="button" class="say" hidden>▶ Ascultă explicația</button></div></div>')

NSOL = 0
def subject(tn, i, s):
    global NSOL
    out = [f'<div class="subj"><h4>Subiectul {i} <span class="pts">{s["p"]}</span></h4><p class="enunt">{H(s["q"])}</p>']
    if s.get("hint"): out.append(f'<p class="hint"><b>Ideea:</b> {H(s["hint"])}</p>')
    if "items" in s:
        for lab, q, lines in s["items"]:
            NSOL += 1
            out.append(f'<div class="it"><p><b>{lab})</b> {H(q)}</p>{solve(lines, f"Rezolvarea lui Vladimir la testul {tn}, subiectul {i}, punctul {lab}")}</div>')
    else:
        NSOL += 1
        out.append(solve(s["lines"], f"Rezolvarea lui Vladimir la testul {tn}, subiectul {i}"))
    out.append("</div>")
    return "".join(out)

# ---------------------------------------------------------------- TESTELE
T = {}
T[3] = dict(tip="Înainte să începi: la puteri cu aceeași bază lucrezi cu exponenții, iar la puteri cu același exponent lucrezi cu bazele. Orice număr la puterea 1 rămâne el însuși, iar orice număr diferit de zero la puterea 0 este 1.", subs=[
 dict(p="2p", q="Efectuați:", hint="Calculezi întâi fiecare putere, apoi faci scăderea.", items=[
  ("a","7^{3} − 5^{2}",["7^{3} − 5^{2}","7^{3} = 7 · 7 · 7 = 343","5^{2} = 5 · 5 = 25","343 − 25 = 318"]),
  ("b","477^{1} − 0^{2012}",["477^{1} − 0^{2012}","477^{1} = 477 (puterea 1 lasă numărul la fel)","0^{2012} = 0 (zero ori zero rămâne zero)","477 − 0 = 477"]),
  ("c","15^{2} − 2^{3}",["15^{2} − 2^{3}","15^{2} = 15 · 15 = 225","2^{3} = 2 · 2 · 2 = 8","225 − 8 = 217"]),
  ("d","(2 · 5)^{2}",["(2 · 5)^{2}","întâi paranteza: 2 · 5 = 10","10^{2} = 10 · 10 = 100"])]),
 dict(p="2p", q="Comparați numerele:", hint="Aceeași bază: e mai mare puterea cu exponentul mai mare. Același exponent: e mai mare puterea cu baza mai mare. Dacă nu ai nici una, nici alta, scrii numerele cu aceeași bază.", items=[
  ("a","35^{78} și 35^{68}",["35^{78} și 35^{68}","aceeași bază, 35","compar exponenții: 78 > 68","35^{78} > 35^{68}"]),
  ("b","17^{222} și 18^{222}",["17^{222} și 18^{222}","același exponent, 222","compar bazele: 17 < 18","17^{222} < 18^{222}"]),
  ("c","32^{32} și 4^{141}",["32^{32} și 4^{141}","le scriu pe amândouă cu baza 2","32 = 2^{5}, deci 32^{32} = (2^{5})^{32} = 2^{160}","4 = 2^{2}, deci 4^{141} = (2^{2})^{141} = 2^{282}","160 < 282","32^{32} < 4^{141}"]),
  ("d","125^{9} și 25^{11}",["125^{9} și 25^{11}","le scriu pe amândouă cu baza 5","125 = 5^{3}, deci 125^{9} = (5^{3})^{9} = 5^{27}","25 = 5^{2}, deci 25^{11} = (5^{2})^{11} = 5^{22}","27 > 22","125^{9} > 25^{11}"])]),
 dict(p="2p", q="Efectuați:", hint="Ordinea: întâi puterile, apoi înmulțirile și împărțirile, la sfârșit adunările și scăderile.", items=[
  ("a","9^{45} : 9^{42} − 2^{1} · 3^{3} + 20^{2}",["9^{45} : 9^{42} − 2^{1} · 3^{3} + 20^{2}","9^{45} : 9^{42} = 9^{3} = 729","2^{1} · 3^{3} = 2 · 27 = 54","20^{2} = 400","729 − 54 + 400","= 675 + 400 = 1075"]),
  ("b","4^{3} · 5^{2} + 225^{1} · 12^{2} − 54^{0}",["4^{3} · 5^{2} + 225^{1} · 12^{2} − 54^{0}","4^{3} · 5^{2} = 64 · 25 = 1600","225^{1} · 12^{2} = 225 · 144 = 32 400","54^{0} = 1","1600 + 32 400 − 1 = 33 999"]),
  ("c","3^{17} · 7^{17} − 21^{17}",["3^{17} · 7^{17} − 21^{17}","același exponent: înmulțesc bazele","3^{17} · 7^{17} = (3 · 7)^{17} = 21^{17}","21^{17} − 21^{17} = 0"]),
  ("d","3^{18} · 8^{18} : (6^{16} · 4^{16})",["3^{18} · 8^{18} : (6^{16} · 4^{16})","3^{18} · 8^{18} = (3 · 8)^{18} = 24^{18}","6^{16} · 4^{16} = (6 · 4)^{16} = 24^{16}","24^{18} : 24^{16} = 24^{2}","= 576"])]),
 dict(p="1p", q="Arătați că numărul c = (2^{40} + 2^{39} + 2^{38}) : 7 este pătrat perfect.", hint="Scoți factor comun puterea cea mai mică. Un pătrat perfect este un număr care se poate scrie ca „ceva la puterea a doua”.",
  lines=["c = (2^{40} + 2^{39} + 2^{38}) : 7","scot factor comun pe 2^{38}","2^{40} = 2^{38} · 2^{2} și 2^{39} = 2^{38} · 2","paranteza = 2^{38} · (4 + 2 + 1) = 2^{38} · 7","c = 2^{38} · 7 : 7 = 2^{38}","2^{38} = (2^{19})^{2}","c este pătrat perfect"]),
 dict(p="1p", q="Determinați ultima cifră a sumei s = 5^{129} + 7^{26}.", hint="Ultimele cifre ale puterilor se repetă. La 7 se repetă din 4 în 4: 7, 9, 3, 1.",
  lines=["s = 5^{129} + 7^{26}","orice putere a lui 5 se termină în 5","7^{1}→7, 7^{2}→9, 7^{3}→3, 7^{4}→1, apoi se repetă","26 : 4 = 6 rest 2","7^{26} se termină ca 7^{2}, adică în 9","5 + 9 = 14","ultima cifră a lui s este 4"]),
 dict(p="1p", q="Scrieți numărul 1010110_{(2)} în baza 10.", hint="În baza 2, fiecare loc valorează o putere a lui 2. De la dreapta la stânga: 1, 2, 4, 8, 16, 32, 64.",
  lines=["1010110 în baza 2","locurile valorează: 64, 32, 16, 8, 4, 2, 1","1·64 + 0·32 + 1·16 + 0·8 + 1·4 + 1·2 + 0·1","= 64 + 16 + 4 + 2","= 86"]),
])
T[4] = dict(tip="Două trucuri folositoare aici: când două puteri au același exponent, le poți împărți împărțind bazele, de exemplu 12^{5} : 6^{5} = 2^{5}. Iar la comparări, dacă exponenții au un divizor comun, îl păstrezi ca exponent și compari ce rămâne.", subs=[
 dict(p="2p", q="Efectuați:", hint="Calculezi fiecare putere, apoi scăderea. La d) începi cu paranteza.", items=[
  ("a","6^{4} − 5^{4}",["6^{4} − 5^{4}","6^{4} = 36 · 36 = 1296","5^{4} = 25 · 25 = 625","1296 − 625 = 671"]),
  ("b","49^{1} − 1^{49}",["49^{1} − 1^{49}","49^{1} = 49","1^{49} = 1 (1 la orice putere este 1)","49 − 1 = 48"]),
  ("c","45^{2} − 2^{2}",["45^{2} − 2^{2}","45^{2} = 45 · 45 = 2025","2^{2} = 4","2025 − 4 = 2021"]),
  ("d","(3^{2} − 3)^{2}",["(3^{2} − 3)^{2}","în paranteză: 3^{2} − 3 = 9 − 3 = 6","6^{2} = 36"])]),
 dict(p="2p", q="Comparați numerele:", hint="La c) te ajuți de un număr aflat la mijloc. La d) observi că 55 și 22 se împart amândouă la 11.", items=[
  ("a","91^{53} și 91^{62}",["91^{53} și 91^{62}","aceeași bază, 91","compar exponenții: 53 < 62","91^{53} < 91^{62}"]),
  ("b","24^{125} și 23^{125}",["24^{125} și 23^{125}","același exponent, 125","compar bazele: 24 > 23","24^{125} > 23^{125}"]),
  ("c","19^{34} și 9^{32}",["19^{34} și 9^{32}","mă ajut de 19^{32}","19^{34} > 19^{32} (exponent mai mare)","19^{32} > 9^{32} (bază mai mare)","19^{34} > 9^{32}"]),
  ("d","2^{55} și 5^{22}",["2^{55} și 5^{22}","55 = 5 · 11 și 22 = 2 · 11","2^{55} = (2^{5})^{11} = 32^{11}","5^{22} = (5^{2})^{11} = 25^{11}","32 > 25","2^{55} > 5^{22}"])]),
 dict(p="2p", q="Efectuați:", hint="Același exponent la împărțire: împarți bazele și păstrezi exponentul.", items=[
  ("a","12^{55} : 6^{55} : 2^{50} − 7^{1} · 5^{0} + 13^{2}",["12^{55} : 6^{55} : 2^{50} − 7^{1} · 5^{0} + 13^{2}","12^{55} : 6^{55} = (12 : 6)^{55} = 2^{55}","2^{55} : 2^{50} = 2^{5} = 32","7^{1} · 5^{0} = 7 · 1 = 7","13^{2} = 169","32 − 7 + 169 = 194"]),
  ("b","(2 · 5)^{3} + 45^{45} : 9^{45} : 5^{44} − 2000^{0}",["(2 · 5)^{3} + 45^{45} : 9^{45} : 5^{44} − 2000^{0}","(2 · 5)^{3} = 10^{3} = 1000","45^{45} : 9^{45} = (45 : 9)^{45} = 5^{45}","5^{45} : 5^{44} = 5^{1} = 5","2000^{0} = 1","1000 + 5 − 1 = 1004"]),
  ("c","15^{38} : 5^{38} − (3^{19})^{2}",["15^{38} : 5^{38} − (3^{19})^{2}","15^{38} : 5^{38} = (15 : 5)^{38} = 3^{38}","(3^{19})^{2} = 3^{38} (19 · 2 = 38)","3^{38} − 3^{38} = 0"]),
  ("d","30^{n+3} : 10^{n+3} − 3^{n} · 3^{3}",["30^{n+3} : 10^{n+3} − 3^{n} · 3^{3}","30^{n+3} : 10^{n+3} = (30 : 10)^{n+3} = 3^{n+3}","3^{n} · 3^{3} = 3^{n+3} (adun exponenții)","3^{n+3} − 3^{n+3} = 0"])]),
 dict(p="1p", q="Arătați că numărul d = (4^{50} + 4^{49} + 4^{48}) : 21 este pătrat perfect și cub perfect.", hint="Cub perfect înseamnă „ceva la puterea a treia”. Exponentul trebuie să se împartă la 2 pentru pătrat și la 3 pentru cub.",
  lines=["d = (4^{50} + 4^{49} + 4^{48}) : 21","scot factor comun pe 4^{48}","paranteza = 4^{48} · (4^{2} + 4 + 1) = 4^{48} · 21","d = 4^{48} · 21 : 21 = 4^{48}","4^{48} = (2^{2})^{48} = 2^{96}","2^{96} = (2^{48})^{2}, deci pătrat perfect","2^{96} = (2^{32})^{3}, deci cub perfect"]),
 dict(p="1p", q="Determinați ultima cifră a sumei s = 8^{283} + 9^{126}.", hint="La 8 ultimele cifre se repetă din 4 în 4: 8, 4, 2, 6. La 9 se repetă din 2 în 2: 9, 1.",
  lines=["s = 8^{283} + 9^{126}","8^{1}→8, 8^{2}→4, 8^{3}→2, 8^{4}→6, apoi se repetă","283 : 4 = 70 rest 3","8^{283} se termină ca 8^{3}, adică în 2","9^{1}→9, 9^{2}→1, apoi se repetă","126 este par, deci 9^{126} se termină în 1","2 + 1 = 3","ultima cifră a lui s este 3"]),
 dict(p="1p", q="Determinați termenul necunoscut x, știind că [(x + 360 : 4) · 5 + 700] : 600 = 2.", hint="Metoda mersului invers: pornești de la rezultat și faci operațiile inverse, de la sfârșit spre început.",
  lines=["[(x + 360 : 4) · 5 + 700] : 600 = 2","360 : 4 = 90","merg invers, de la sfârșit","(x + 90) · 5 + 700 = 2 · 600 = 1200","(x + 90) · 5 = 1200 − 700 = 500","x + 90 = 500 : 5 = 100","x = 100 − 90 = 10","probă: (10 + 90) · 5 + 700 = 1200 și 1200 : 600 = 2"]),
])
T[5] = dict(tip="Când vezi o putere la exponent, ca 3 la puterea 3^{1}, calculezi întâi exponentul. La sumele lungi de puteri, numeri termenii și îi grupezi câte atâția încât prima grupă să dea numărul cerut.", subs=[
 dict(p="4p", q="Calculați:", hint="Regulile de bază: a^{0} = 1, a^{1} = a, la înmulțire aduni exponenții, la împărțire îi scazi, la putere ridicată la putere îi înmulțești.", items=[
  ("a","2^{0} + 0^{3} + 1^{4} + 4^{1} + 5^{2}",["2^{0} + 0^{3} + 1^{4} + 4^{1} + 5^{2}","2^{0} = 1, 0^{3} = 0, 1^{4} = 1","4^{1} = 4, 5^{2} = 25","1 + 0 + 1 + 4 + 25 = 31"]),
  ("b","5^{20} · 5 − 5^{21}",["5^{20} · 5 − 5^{21}","5 = 5^{1}","5^{20} · 5^{1} = 5^{21} (20 + 1 = 21)","5^{21} − 5^{21} = 0"]),
  ("c","6^{40} : 6^{38}",["6^{40} : 6^{38}","scad exponenții: 40 − 38 = 2","= 6^{2} = 36"]),
  ("d","(7^{8})^{7} : 7^{54}",["(7^{8})^{7} : 7^{54}","(7^{8})^{7} = 7^{56} (8 · 7 = 56)","7^{56} : 7^{54} = 7^{2}","= 49"])]),
 dict(p="1p", q="Calculați: 3^{28} : 9^{12} + 3^{3^{1}} − 3^{0} · [729 : 3^{5} + 3^{3} : (3 · 3^{2} − 18^{1})].", hint="Începi cu paranteza rotundă, apoi cea dreaptă. 9 se scrie 3^{2}, ca să ai aceeași bază.",
  lines=["9^{12} = (3^{2})^{12} = 3^{24}","3^{28} : 3^{24} = 3^{4} = 81","exponentul 3^{1} este 3, deci am 3^{3} = 27","3^{0} = 1","729 : 3^{5} = 729 : 243 = 3","3 · 3^{2} − 18^{1} = 27 − 18 = 9","3^{3} : 9 = 27 : 9 = 3","paranteza dreaptă: 3 + 3 = 6","81 + 27 − 1 · 6","= 108 − 6 = 102"]),
 dict(p="1p", q="Fie a = 1^{33} + 4^{34} + 7^{35}. Determinați ultima cifră a numărului a.", hint="La 4 ultimele cifre sunt 4 (exponent impar) și 6 (exponent par). La 7 se repetă 7, 9, 3, 1.",
  lines=["a = 1^{33} + 4^{34} + 7^{35}","1^{33} = 1, se termină în 1","4^{1}→4, 4^{2}→6, apoi se repetă","34 este par, deci 4^{34} se termină în 6","7^{1}→7, 7^{2}→9, 7^{3}→3, 7^{4}→1","35 : 4 = 8 rest 3, deci 7^{35} se termină în 3","1 + 6 + 3 = 10","ultima cifră a lui a este 0"]),
 dict(p="1p", q="Comparați numerele 2^{90} și 3^{54}.", hint="Bazele nu se pot face egale, așa că faci exponenții egali. 90 și 54 se împart amândouă la 18.",
  lines=["2^{90} și 3^{54}","caut același exponent","90 = 5 · 18 și 54 = 3 · 18","2^{90} = (2^{5})^{18} = 32^{18}","3^{54} = (3^{3})^{18} = 27^{18}","32 > 27","2^{90} > 3^{54}"]),
 dict(p="2p", q="Fie S = 2^{0} + 2^{1} + 2^{2} + 2^{3} + … + 2^{99}.", items=[
  ("a","Demonstrați că S se împarte exact la 15.",["S = 2^{0} + 2^{1} + 2^{2} + … + 2^{99}","sunt 100 de termeni (de la 0 la 99)","îi grupez câte 4: 100 : 4 = 25 de grupe","2^{0} + 2^{1} + 2^{2} + 2^{3} = 1 + 2 + 4 + 8 = 15","2^{4} + 2^{5} + 2^{6} + 2^{7} = 2^{4} · 15","… ultima grupă este 2^{96} · 15","S = 15 · (1 + 2^{4} + 2^{8} + … + 2^{96})","S se împarte exact la 15"]),
  ("b","Arătați că S are cel puțin 30 de cifre.",["S este mai mare decât ultimul lui termen, 2^{99}","știu că 2^{10} = 1024 > 1000 = 10^{3}","2^{99} = 2^{9} · 2^{90} = 512 · (2^{10})^{9}","512 > 100 = 10^{2}","(2^{10})^{9} > (10^{3})^{9} = 10^{27}","2^{99} > 10^{2} · 10^{27} = 10^{29}","10^{29} este 1 urmat de 29 de zerouri: 30 de cifre","S > 10^{29}, deci S are cel puțin 30 de cifre"])]),
])
T[6] = dict(tip="La ecuațiile cu necunoscuta la exponent, desfaci puterile: 3^{x+2} înseamnă 3^{x} · 3^{2}. Apoi scoți factor comun pe 3^{x}.", subs=[
 dict(p="4p", q="Calculați:", hint="a^{0} = 1, a^{1} = a. Aceeași bază: la înmulțire aduni exponenții, la împărțire îi scazi.", items=[
  ("a","7^{0} + 1^{3} + 0^{4} + 8^{1} + 7^{2}",["7^{0} + 1^{3} + 0^{4} + 8^{1} + 7^{2}","7^{0} = 1, 1^{3} = 1, 0^{4} = 0","8^{1} = 8, 7^{2} = 49","1 + 1 + 0 + 8 + 49 = 59"]),
  ("b","4^{27} · 4 : 4^{28}",["4^{27} · 4 : 4^{28}","4^{27} · 4^{1} = 4^{28}","4^{28} : 4^{28} = 4^{0}","= 1"]),
  ("c","8^{40} : 8^{38}",["8^{40} : 8^{38}","scad exponenții: 40 − 38 = 2","= 8^{2} = 64"]),
  ("d","(3^{8})^{5} : 3^{37}",["(3^{8})^{5} : 3^{37}","(3^{8})^{5} = 3^{40} (8 · 5 = 40)","3^{40} : 3^{37} = 3^{3}","= 27"])]),
 dict(p="1p", q="Calculați: 2^{30} : 2^{25} + 2^{4^{0}} − 2^{1} · [128 : 2^{5} + 2^{3} : (2 · 2^{4} − 24^{1})].", hint="Exponentul 4^{0} se calculează primul: 4^{0} = 1.",
  lines=["2^{30} : 2^{25} = 2^{5} = 32","exponentul 4^{0} este 1, deci am 2^{1} = 2","128 : 2^{5} = 128 : 32 = 4","2 · 2^{4} − 24^{1} = 32 − 24 = 8","2^{3} : 8 = 8 : 8 = 1","paranteza dreaptă: 4 + 1 = 5","32 + 2 − 2 · 5","= 34 − 10 = 24"]),
 dict(p="1p", q="Rezolvați ecuația 3^{x+3} + 3^{x+2} − 3^{x} = 315.", hint="Fiecare termen îl are pe 3^{x} înăuntru. Îl scoți factor comun.",
  lines=["3^{x+3} + 3^{x+2} − 3^{x} = 315","3^{x+3} = 3^{x} · 3^{3} = 3^{x} · 27","3^{x+2} = 3^{x} · 3^{2} = 3^{x} · 9","scot factor comun pe 3^{x}","3^{x} · (27 + 9 − 1) = 315","3^{x} · 35 = 315","3^{x} = 315 : 35 = 9 = 3^{2}","x = 2","probă: 3^{5} + 3^{4} − 3^{2} = 243 + 81 − 9 = 315"]),
 dict(p="1p", q="Comparați numerele 8^{23} și 16^{17}.", hint="8 și 16 sunt amândouă puteri ale lui 2.",
  lines=["8^{23} și 16^{17}","le scriu pe amândouă cu baza 2","8 = 2^{3}, deci 8^{23} = 2^{69} (3 · 23 = 69)","16 = 2^{4}, deci 16^{17} = 2^{68} (4 · 17 = 68)","69 > 68","8^{23} > 16^{17}"]),
 dict(p="2p", q="Fie S = 1 + 3 + 3^{2} + 3^{3} + … + 3^{80}.", items=[
  ("a","Arătați că restul împărțirii lui S la 13 este 0.",["S = 1 + 3 + 3^{2} + … + 3^{80}","sunt 81 de termeni (1 este 3^{0})","îi grupez câte 3: 81 : 3 = 27 de grupe","1 + 3 + 3^{2} = 1 + 3 + 9 = 13","3^{3} + 3^{4} + 3^{5} = 3^{3} · 13","… ultima grupă este 3^{78} · 13","S = 13 · (1 + 3^{3} + 3^{6} + … + 3^{78})","S se împarte exact la 13, deci restul este 0"]),
  ("b","Demonstrați că 2S > 27^{27} − 9.",["înmulțesc S cu 3","3 · S = 3 + 3^{2} + 3^{3} + … + 3^{81}","scad S: termenii de la 3 la 3^{80} dispar","3 · S − S = 3^{81} − 1","2 · S = 3^{81} − 1","27^{27} = (3^{3})^{27} = 3^{81}","2 · S = 27^{27} − 1","cine scade mai puțin rămâne cu mai mult","27^{27} − 1 > 27^{27} − 9, deci 2S > 27^{27} − 9"])]),
])
T[7] = dict(tip="Un pătrat perfect se termină numai în 0, 1, 4, 5, 6 sau 9. Dacă un număr se termină în 2, 3, 7 sau 8, sigur nu este pătrat perfect.", subs=[
 dict(p="4p", q="Calculați:", hint="a^{0} = 1, a^{1} = a. La putere ridicată la putere înmulțești exponenții.", items=[
  ("a","5^{0} + 0^{7} + 1^{3} + 10^{1} + 7^{2}",["5^{0} + 0^{7} + 1^{3} + 10^{1} + 7^{2}","5^{0} = 1, 0^{7} = 0, 1^{3} = 1","10^{1} = 10, 7^{2} = 49","1 + 0 + 1 + 10 + 49 = 61"]),
  ("b","7^{20} · 7^{1} − 7^{21}",["7^{20} · 7^{1} − 7^{21}","7^{20} · 7^{1} = 7^{21} (20 + 1 = 21)","7^{21} − 7^{21} = 0"]),
  ("c","2^{46} : 2^{43}",["2^{46} : 2^{43}","scad exponenții: 46 − 43 = 3","= 2^{3} = 8"]),
  ("d","(7^{7})^{8} : (7^{9})^{6}",["(7^{7})^{8} : (7^{9})^{6}","(7^{7})^{8} = 7^{56} (7 · 8 = 56)","(7^{9})^{6} = 7^{54} (9 · 6 = 54)","7^{56} : 7^{54} = 7^{2}","= 49"])]),
 dict(p="1p", q="Calculați: 7^{30} : 49^{15} + 7^{2^{0}} + 7^{1} · [2401 : 7^{3} + 7^{2} : (7 · 7^{2} − 336^{1})].", hint="49 = 7^{2}. Exponentul 2^{0} se calculează primul: 2^{0} = 1.",
  lines=["49^{15} = (7^{2})^{15} = 7^{30}","7^{30} : 7^{30} = 7^{0} = 1","exponentul 2^{0} este 1, deci am 7^{1} = 7","2401 : 7^{3} = 2401 : 343 = 7","7 · 7^{2} − 336^{1} = 343 − 336 = 7","7^{2} : 7 = 49 : 7 = 7","paranteza dreaptă: 7 + 7 = 14","1 + 7 + 7 · 14","= 8 + 98 = 106"]),
 dict(p="1p", q="Arătați că numărul 4^{15} este pătrat perfect.", hint="Scrii numărul ca o putere cu exponent par, apoi ca „ceva la puterea a doua”.",
  lines=["4^{15}","4 = 2^{2}","4^{15} = (2^{2})^{15} = 2^{30}","2^{30} = (2^{15})^{2}","4^{15} este pătratul lui 2^{15}, deci pătrat perfect"]),
 dict(p="1p", q="Scrieți numărul 35^{37} ca sumă de două cuburi perfecte.", hint="35 = 27 + 8, adică 3^{3} + 2^{3}. Restul, 35^{36}, este cub perfect, pentru că 36 se împarte la 3.",
  lines=["35^{37}","35 = 27 + 8 = 3^{3} + 2^{3}","35^{37} = 35 · 35^{36}","35^{36} = (35^{12})^{3}, un cub perfect","35^{37} = (3^{3} + 2^{3}) · (35^{12})^{3}","= 3^{3} · (35^{12})^{3} + 2^{3} · (35^{12})^{3}","= (3 · 35^{12})^{3} + (2 · 35^{12})^{3}"]),
 dict(p="2p", q="Fie a = 1 · 2 · 3 · 4 · … · n + 57.", items=[
  ("a","Pentru n = 10, arătați că a nu este pătrat perfect.",["a = 1 · 2 · 3 · … · 10 + 57","în produs apar 2 și 5, iar 2 · 5 = 10","deci produsul se termină în 0","a se termină în 0 + 7, adică în 7","pătratele perfecte se termină în 0, 1, 4, 5, 6 sau 9","niciodată în 7: a nu este pătrat perfect"]),
  ("b","Determinați numărul natural n pentru care a este pătrat perfect.",["dacă n ≥ 5, produsul îi conține pe 2 și pe 5","atunci a se termină în 7 și nu e pătrat perfect","rămân de încercat n = 1, 2, 3, 4","n = 1: 1 + 57 = 58, nu","n = 2: 2 + 57 = 59, nu","n = 3: 6 + 57 = 63, nu","n = 4: 24 + 57 = 81 = 9^{2}, da","n = 4"])]),
])

# ------------------------------------------------- verificarea calculelor
import math
assert 7**3-5**2==318 and 15**2-2**3==217 and 35**78>35**68 and 17**222<18**222 and 32**32<4**141 and 125**9>25**11
assert 9**45//9**42-2*3**3+20**2==1075 and 4**3*5**2+225*12**2-1==33999 and 3**17*7**17==21**17 and 3**18*8**18//(6**16*4**16)==576
assert (2**40+2**39+2**38)//7==(2**19)**2 and (5**129+7**26)%10==4 and int("1010110",2)==86
assert 6**4-5**4==671 and 45**2-4==2021 and 91**53<91**62 and 24**125>23**125 and 19**34>9**32 and 2**55>5**22
assert 12**55//6**55//2**50-7+169==194 and 10**3+45**45//9**45//5**44-1==1004 and 15**38//5**38==(3**19)**2
assert (4**50+4**49+4**48)//21==(2**48)**2==(2**32)**3 and (8**283+9**126)%10==3 and ((10+360//4)*5+700)//600==2
assert 1+0+1+4+25==31 and 6**40//6**38==36 and (7**8)**7//7**54==49
assert 3**28//9**12+3**(3**1)-3**0*(729//3**5+3**3//(3*3**2-18))==102
assert (1+4**34+7**35)%10==0 and 2**90>3**54
S=sum(2**k for k in range(100)); assert S%15==0 and len(str(S))>=30 and 2**99>10**29
assert 1+1+0+8+49==59 and 4**27*4//4**28==1 and 8**40//8**38==64 and (3**8)**5//3**37==27
assert 2**30//2**25+2**(4**0)-2*(128//2**5+2**3//(2*2**4-24))==24
assert 3**5+3**4-3**2==315 and 8**23>16**17
S=sum(3**k for k in range(81)); assert S%13==0 and 2*S==27**27-1
assert 1+0+1+10+49==61 and 2**46//2**43==8 and (7**7)**8//(7**9)**6==49
assert 7**30//49**15+7**(2**0)+7*(2401//7**3+7**2//(7*7**2-336))==106
assert 4**15==(2**15)**2 and 35**37==(3*35**12)**3+(2*35**12)**3
sq=[n for n in range(1,60) if math.isqrt(math.factorial(n)+57)**2==math.factorial(n)+57]; assert sq==[4]
assert 7*1000+0*100+4*10+9==7049

# ---------------------------------------------------------------- LECȚIA
def box(s): return f'<p class="fbox">{H(s)}</p>'
lesson = ['<details class="lesson" id="lectia-baza-10"><summary><span class="n">★</span><span class="t">Scrierea desfășurată a numerelor naturale în baza 10 cu ajutorul puterilor</span></summary><div class="body">',
 prof("Explicația","Într-un număr, fiecare cifră valorează altceva, după locul pe care stă. În 435, cifra 4 înseamnă 4 sute, 3 înseamnă 3 zeci, iar 5 înseamnă 5 unități. Suta, zecea și unitatea sunt puteri ale lui 10: 100 = 10^{2}, 10 = 10^{1} și 1 = 10^{0}. Scrierea desfășurată arată cât valorează fiecare cifră: cifra se înmulțește cu puterea lui 10 de pe locul ei. Ultima cifră are mereu puterea 0, iar exponenții cresc cu câte 1 spre stânga."),
 '<div class="ex"><h4>Ne amintim</h4>',
 f'<p>{H("23 = 20 + 3 = 2 · 10 + 3 · 1 = 2 · 10^{1} + 3 · 10^{0}")}</p>',
 f'<p>{H("435 = 400 + 30 + 5 = 4 · 100 + 3 · 10 + 5 · 1 = 4 · 10^{2} + 3 · 10^{1} + 5 · 10^{0}")}</p>',
 '<h4>Regula, pentru orice număr</h4><p class="sm">Bara de deasupra arată că literele sunt cifrele unui număr, nu o înmulțire.</p><div class="fboxes">',
 box("~ab~ = a · 10^{1} + b · 10^{0}"), box("~abc~ = a · 10^{2} + b · 10^{1} + c · 10^{0}"),
 box("~abcd~ = a · 10^{3} + b · 10^{2} + c · 10^{1} + d · 10^{0}"),
 box("~abcde~ = a · 10^{4} + b · 10^{3} + c · 10^{2} + d · 10^{1} + e · 10^{0}"),
 box("~abcdef~ = a · 10^{5} + b · 10^{4} + c · 10^{3} + d · 10^{2} + e · 10^{1} + f · 10^{0}"),
 '</div><h4>Exercițiul din lecție, rezolvat de Vladimir</h4><p>Descompuneți numărul 634 în baza 10.</p>',
 nb(["634 are 3 cifre: 6 sute, 3 zeci, 4 unități","6 stă pe locul sutelor: 6 · 10^{2}","3 stă pe locul zecilor: 3 · 10^{1}","4 stă pe locul unităților: 4 · 10^{0}","634 = 6 · 10^{2} + 3 · 10^{1} + 4 · 10^{0}"], "Rezolvarea lui Vladimir la exercițiul din lecție"),
 f'<p class="obs"><b>Observație.</b> Merge și invers: {H("6 · 10^{2} + 3 · 10^{1} + 4 · 10^{0} = 600 + 30 + 4 = 634")}.</p></div>',
 '<h4>Exersează și tu</h4>']
extra = [
 ("Descompune numărul 78 în baza 10.",["78 are 2 cifre","7 zeci și 8 unități","78 = 7 · 10^{1} + 8 · 10^{0}"]),
 ("Descompune numărul 2 965 în baza 10.",["2 965 are 4 cifre","prima cifră primește puterea 3","2 965 = 2 · 10^{3} + 9 · 10^{2} + 6 · 10^{1} + 5 · 10^{0}"]),
 ("Descompune numărul 5 028 în baza 10. Atenție la zero!",["5 028 are 4 cifre","pe locul sutelor stă 0, îl scriu și pe el","5 028 = 5 · 10^{3} + 0 · 10^{2} + 2 · 10^{1} + 8 · 10^{0}"]),
 ("Descompune numărul 90 306 în baza 10.",["90 306 are 5 cifre","prima cifră primește puterea 4","90 306 = 9 · 10^{4} + 0 · 10^{3} + 3 · 10^{2} + 0 · 10^{1} + 6 · 10^{0}"]),
 ("Ce număr este 7 · 10^{3} + 0 · 10^{2} + 4 · 10^{1} + 9 · 10^{0}?",["7 · 10^{3} = 7000","0 · 10^{2} = 0","4 · 10^{1} = 40","9 · 10^{0} = 9","7000 + 0 + 40 + 9 = 7049"]),
]
lesson.append('<ol class="exs">')
for i,(q,lines) in enumerate(extra,1):
    NSOL += 1
    lesson.append(f'<li>{H(q)}{solve(lines, f"Rezolvarea lui Vladimir la exercițiul {i}")}</li>')
lesson.append('</ol><p class="check"><b>Întrebarea de verificare.</b> De ce ultima cifră a unui număr se înmulțește cu 10<sup>0</sup> și nu cu 10<sup>1</sup>?</p></div></details>')
NSOL += 1  # exercitiul din lectie

# ---------------------------------------------------------------- SECȚIUNEA
out = ['<!--TESTE:START-->',
 '<h2 id="teste">Lecția de la clasă și testele, cu rezolvări</h2>',
 '<p class="sub">Lecția din 21 decembrie și testele 3–7 despre puteri. Rezolvă întâi singur, pe caiet, 50 de minute pentru un test. Abia apoi apasă pe „Vezi cum rezolvă Vladimir” și compară.</p>',
 '<nav class="tnav" aria-label="Sari la un test"><a href="#lectia-baza-10">Lecția</a>' + "".join(f'<a href="#test-{n}">Testul {n}</a>' for n in sorted(T)) + '</nav>',
 "".join(lesson)]
for n in sorted(T):
    t = T[n]
    out.append(f'<details class="lesson" id="test-{n}"><summary><span class="n">{n}</span><span class="t">Testul {n}</span></summary><div class="body">')
    out.append(prof("Sfatul profesorului", t["tip"]))
    for i, s in enumerate(t["subs"], 1): out.append(subject(n, i, s))
    out.append('<p class="nota"><b>Notă.</b> Timp de lucru: 50 de minute. Se acordă 1 punct din oficiu.</p></div></details>')
out.append('<!--TESTE:END-->')
section = "\n".join(out)

CSS = '''/*TESTE-CSS*/
sup{font-size:.68em;line-height:0;vertical-align:.55em}
sup sup{font-size:.8em}
.ov{text-decoration:overline}
.tnav{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}
.tnav a{display:inline-flex;align-items:center;min-height:44px;padding:8px 16px;border-radius:999px;border:1px solid var(--border);background:var(--surface);text-decoration:none;font-weight:600;font-size:15px}
.tnav a:hover{border-color:var(--accent)}
.subj{margin-top:18px;padding-top:2px;border-top:1px dashed var(--border)}
.subj:first-of-type{border-top:0}
.pts{display:inline-block;margin-left:6px;padding:2px 9px;border-radius:999px;background:var(--mark-soft);color:var(--mark);font-family:Inter,system-ui,sans-serif;font-size:12px;letter-spacing:0;text-transform:none}
.enunt{font-weight:600}
.hint{font-size:15px;color:var(--muted);padding:8px 12px;border-left:3px solid var(--mark);background:var(--mark-soft);border-radius:0 10px 10px 0}
.it{margin:10px 0 4px}
.it>p{margin:0}
.fboxes{display:flex;flex-direction:column;align-items:flex-start;gap:8px;margin:6px 0 4px}
.fbox{margin:0!important;padding:6px 12px;border:1.5px solid var(--text);border-radius:8px;background:var(--surface);max-width:100%;overflow-x:auto}
.sm{font-size:14.5px;color:var(--muted)}
.obs{margin-top:14px!important}
.nota{margin-top:20px!important;font-size:14.5px;color:var(--muted)}
@media (max-width:420px){.subj .solve{margin-left:0}}
.nb sup{font-size:.7em;vertical-align:.5em}
/*TESTE-CSS-END*/
'''
s = open(PAGE, encoding="utf-8").read()
s = re.sub(r"/\*TESTE-CSS\*/.*?/\*TESTE-CSS-END\*/\n", "", s, flags=re.S)
s = s.replace("</style>", CSS + "</style>", 1)
if "<!--TESTE:START-->" in s:
    s = re.sub(r"<!--TESTE:START-->.*?<!--TESTE:END-->", lambda m: section, s, flags=re.S)
else:
    s = s.replace('\n<p class="foot">', "\n" + section + '\n\n<p class="foot">', 1)
open(PAGE, "w", encoding="utf-8").write(s)
print("rezolvari:", NSOL)
