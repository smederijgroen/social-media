"""Teksten over de Blender-reel (doorzichtige laag, 1080x1920). Gebruik: python3 tekst.py <map met node_modules> <uit.html>"""
import sys
from basis import *
NM, UIT = sys.argv[1:3]
K = [(0, 2.35, "Compleet opnieuw<br>beginnen?"), (3.35, 7.15, "Uw nieuwe<br>website"), (7.3, 10.55, "Met een webshop<br>op maat"), (10.7, 14.55, "Zelf aanpassen,<br>ook op uw telefoon"), (14.7, 18.55, "Elke aanvraag<br>op één plek"), (18.7, 21.35, "Alles werkt<br>samen"), (21.6, 99, "Vertel ons<br>uw idee")]
open(UIT, "w").write(f"""<!doctype html><html lang="nl"><meta charset="utf-8"><style>{face(NM)}{BASIS}
html,body{{width:1080px;height:1920px;background:transparent}}.t{{position:absolute;left:0;right:0;top:270px;text-align:center;font-size:104px;line-height:1.04;color:#16181C}}
#prijs{{position:absolute;left:50%;top:1500px;transform:translateX(-50%);background:#fff;color:#16181C;border-radius:99px;padding:26px 52px;font-size:46px;font-weight:500;white-space:nowrap}}</style><body>
{"".join(f'<div class="t kop" data-a="{a}" data-b="{b}">{x}</div>' for a, b, x in K)}<div id="prijs">Website vanaf €995 eenmalig, excl. btw</div>
<script>const cl=x=>Math.min(1,Math.max(0,x)),e=(t,a,d)=>1-Math.pow(1-cl((t-a)/d),3);
window.render=t=>{{document.querySelectorAll('.t').forEach(x=>{{const a=+x.dataset.a,b=+x.dataset.b,p=a?e(t,a,.4):1,o=t<b?p*(1-cl((t-b+.15)/.15)):0;x.style.opacity=o;x.style.transform=`translateY(${{(1-p)*36}}px)`}});
const p=e(t,22.4,.4);document.getElementById('prijs').style.opacity=p}};render(0);</script></body></html>""")
