#!/usr/bin/env python3
"""v4-pov.html : dessine les six « photos » à partir du chien et du chat de designs/outils/illustrations_animaux.py.
Usage : python3 v4-pov.py puis node ../../outils/rendu.cjs video v4-pov.html ../v4-pov.mp4"""
import os, re, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ICI, "..", "..", "..", "designs", "outils"))
import illustrations_animaux as ia

E = re.findall(r'<g .*?</g>|<(?:path|ellipse|circle)[^>]*/>', ia.chien_svg(None))
corps, og, od, crane, yeux, reste = E[:7], E[7], E[8], E[9:14], E[14:20], E[20:]
assert 'M318 300' in og and 'M682 300' in od and all('cy="4' in y or 'cy="39' in y for y in yeux), "ordre des tracés changé"
J = "".join
nez, bouche, points = reste[0], reste[1:5], reste[5:]
chien = J(corps) + f'<g class="tete"><g class="og">{og}</g><g class="od">{od}</g>' + J(crane + yeux + reste) + '</g>'
TRAIT = 'fill="none" stroke="#2B2622" stroke-linecap="round" stroke-linejoin="round"'
atchoum = (J(corps) + f'<g class="tete"><g class="og">{og}</g><g class="od">{od}</g>' + J(crane)
  + f'<path d="M374 388 L434 414 L374 436 M626 388 L566 414 L626 436" stroke-width="15" {TRAIT}/>' + nez
  + '<path d="M438 572 C450 552 550 552 562 572 C572 640 548 676 500 676 C452 676 428 640 438 572 Z" fill="#2B2622"/>'
  + '<path d="M456 640 C470 612 530 612 544 640 C534 668 520 676 500 676 C480 676 466 668 456 640 Z" fill="#E58C8A"/>'
  + J(points) + '</g>')
ROUX, RAYE = "#E08A47", "#B9612C"
S = lambda n, dedans, fond: (f'<div class="photo" id="p{n}"><svg viewBox="0 0 1000 960" preserveAspectRatio="xMidYMid slice">'
                             f'<rect width="1000" height="960" fill="{fond}"/>{dedans}</svg></div>')
photos = [
  # 1. flou : tout a bougé
  S(1, '<defs><filter id="fl" x="-40%" y="-20%" width="180%" height="140%"><feGaussianBlur stdDeviation="30 5"/></filter>'
       '<filter id="fd" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="16 3"/></filter></defs>'
       '<g filter="url(#fd)"><rect x="-60" y="560" width="1120" height="460" fill="#8E9DBE"/><rect x="-60" y="500" width="250" height="500" rx="60" fill="#7C8CB0"/>'
       '<rect x="810" y="500" width="250" height="500" rx="60" fill="#7C8CB0"/><rect x="640" y="90" width="210" height="260" fill="#fff"/><rect x="668" y="118" width="154" height="204" fill="#E8A0B4"/></g>'
       f'<g filter="url(#fl)"><g class="fant" opacity=".38">{chien}</g><g class="net" opacity=".9">{chien}</g></g>', "#FCEFF3"),
  # 2. parti : il ne reste que l'arrière du chat
  S(2, '<rect y="690" width="1000" height="270" fill="#F3D3DC"/><rect y="676" width="1000" height="16" fill="#fff"/>'
       '<ellipse cx="420" cy="838" rx="330" ry="62" fill="#fff" opacity=".75"/><ellipse cx="420" cy="838" rx="262" ry="44" fill="#E8A0B4" opacity=".55"/>'
       '<g class="chat2"><ellipse cx="900" cy="850" rx="230" ry="20" fill="#1B2A4A" opacity=".12"/>'
       f'<path d="M905 640 L905 815 C905 850 838 850 842 846 C836 818 868 812 870 800 L850 640 Z" fill="{RAYE}"/>'
       f'<g class="queue"><path id="q2" d="M742 520 C640 480 640 380 690 320 C740 255 690 170 610 190" fill="none" stroke="{ROUX}" stroke-width="62" stroke-linecap="round"/>'
       f'<path d="M742 520 C640 480 640 380 690 320 C740 255 690 170 610 190" fill="none" stroke="{RAYE}" stroke-width="62" stroke-dasharray="20 62" stroke-dashoffset="-70"/></g>'
       f'<path d="M1300 420 C1120 400 900 400 790 440 C700 474 680 560 690 640 C696 700 722 730 742 760 L742 800 C742 812 690 818 694 850 C700 858 800 858 812 850 C820 800 840 760 880 730 C960 716 1100 720 1300 720 Z" fill="{ROUX}"/>'
       f'<path d="M800 440 L826 530 M880 424 L902 520 M960 416 L976 510 M694 610 L770 602 M704 676 L776 658" stroke="{RAYE}" stroke-width="20" stroke-linecap="round"/></g>', "#FCEFF3"),
  # 3. atchoum : yeux fermés
  S(3, f'<circle cx="500" cy="470" r="400" fill="#fff" opacity=".45"/>{atchoum}'
       '<g class="gouttes" stroke="#fff" stroke-width="16" stroke-linecap="round"><path d="M330 690 L230 740 M392 742 L330 830 M670 690 L770 740 M608 742 L670 830"/></g>', "#AEBBD6"),
  # 4. vexé : de dos, devant la fenêtre
  S(4, '<rect x="190" y="60" width="620" height="640" rx="10" fill="#fff"/><rect x="222" y="92" width="262" height="576" fill="#C9D5EC"/><rect x="516" y="92" width="262" height="576" fill="#C9D5EC"/>'
       '<circle cx="690" cy="200" r="46" fill="#fff"/><rect x="130" y="700" width="740" height="36" rx="8" fill="#fff"/><rect y="736" width="1000" height="224" fill="#D98BA2"/>'
       f'<g class="bout"><path d="M610 850 C760 900 850 850 830 760" fill="none" stroke="{RAYE}" stroke-width="58" stroke-linecap="round"/><path d="M610 850 C730 890 800 868 822 818" fill="none" stroke="{ROUX}" stroke-width="58" stroke-linecap="round"/></g>'
       f'<path d="M500 420 C640 420 700 600 716 740 C730 860 660 900 500 900 C340 900 270 860 284 740 C300 600 360 420 500 420 Z" fill="{ROUX}"/>'
       f'<g class="dos"><g class="o1"><path d="M352 330 L352 158 C354 140 370 136 382 146 L486 236 Z" fill="{ROUX}"/></g><g class="o2"><path d="M648 330 L648 158 C646 140 630 136 618 146 L514 236 Z" fill="{ROUX}"/></g>'
       f'<path d="M500 212 C626 212 690 280 688 372 C686 470 610 520 500 522 C390 520 314 470 312 372 C310 280 374 212 500 212 Z" fill="{ROUX}"/>'
       f'<path d="M440 226 L440 296 M500 220 L500 316 M560 226 L560 296" stroke="{RAYE}" stroke-width="20" stroke-linecap="round"/></g>'
       f'<path d="M500 560 L500 830 M410 610 C440 634 460 640 472 640 M590 610 C560 634 540 640 528 640 M380 700 C420 728 450 734 472 734 M620 700 C580 728 550 734 528 734 M372 792 C420 816 450 820 472 820 M628 792 C580 816 550 820 528 820" fill="none" stroke="{RAYE}" stroke-width="20" stroke-linecap="round"/>', "#E8A0B4"),
]
# 5 puis 6 : le même portrait, d'abord collé à la truffe, puis entier (fond identique à celui de l'affiche)
portrait = ia.chien_svg().replace('viewBox="0 0 1000 1000"', 'id="cam" viewBox="0 0 1000 1000" preserveAspectRatio="xMidYMid slice"').replace('id="fd"', 'id="fp"').replace('#fd', '#fp')
modele = open(os.path.join(ICI, "v4-pov.modele.html"), encoding="utf-8").read()
open(os.path.join(ICI, "v4-pov.html"), "w", encoding="utf-8").write(modele.replace("@@PHOTOS@@", "\n".join(photos)).replace("@@PORTRAIT@@", portrait))
print("v4-pov.html écrit")
