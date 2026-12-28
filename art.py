"""Draws the pictures once as SVG. The new site uses the SVG, the old site gets big PNG exports of the same drawings."""
import math, random
from pathlib import Path
D = Path(__file__).parent; N, Y, P, W, G, R = "#10212E", "#FFD21F", "#1F6F8B", "#F4F6F5", "#B9C7CC", "#D8432B"
def wheel(x, y, r): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{N}"/><circle cx="{x}" cy="{y}" r="{r*.62:.0f}" fill="{G}"/>' + "".join(f'<path d="M{x} {y}L{x+r*.6*math.cos(a*math.pi/3):.0f} {y+r*.6*math.sin(a*math.pi/3):.0f}" stroke="{N}" stroke-width="{r*.14:.0f}"/>' for a in range(6)) + f'<circle cx="{x}" cy="{y}" r="{r*.16:.0f}" fill="{N}"/>'
def car(x, y, c): return f'<g transform="translate({x} {y})"><path d="M20 150C20 108 40 98 92 92L150 38C160 28 172 24 188 24H330C350 24 362 30 374 42L424 92C486 98 512 112 514 150V172C514 182 508 188 498 188H40C28 188 20 180 20 168Z" fill="{c}"/><path d="M118 92L164 50C168 46 174 44 180 44H240V92Z" fill="{W}"/><path d="M258 44H326C336 44 344 47 350 53L390 92H258Z" fill="{W}"/><path d="M249 96V178" stroke="{N}" stroke-width="3" opacity=".5"/><rect x="266" y="108" width="34" height="8" rx="4" fill="{N}"/><path d="M498 118h14v24h-10z" fill="{R}"/><path d="M22 120h18v20H20z" fill="{Y}"/>{wheel(120,188,40)}{wheel(414,188,40)}</g>'
def workshop():
    b = f'<rect width="1200" height="700" fill="{P}"/><rect y="560" width="1200" height="140" fill="{N}"/>'
    for x in range(0, 1200, 60): b += f'<path d="M{x} 0V560" stroke="#1A6079" stroke-width="3"/>'
    b += f'<rect x="70" y="90" width="330" height="190" rx="8" fill="#164F63"/>'
    r = random.Random(2)
    for i in range(7): x = 100 + i * 42; h = r.randint(70, 140); b += f'<rect x="{x}" y="115" width="12" height="{h}" rx="5" fill="{G}"/><circle cx="{x+6}" cy="{118+h}" r="14" fill="{G}"/><circle cx="{x+6}" cy="{118+h}" r="6" fill="#164F63"/>'
    b += f'<rect x="60" y="400" width="250" height="160" rx="6" fill="{R}"/>' + "".join(f'<rect x="72" y="{y}" width="226" height="28" rx="3" fill="#B93420"/><rect x="150" y="{y+10}" width="70" height="7" rx="3" fill="{W}"/>' for y in (412, 448, 484, 520))
    b += f'<rect x="470" y="120" width="34" height="440" fill="{Y}"/><rect x="1080" y="120" width="34" height="440" fill="{Y}"/><rect x="470" y="372" width="644" height="24" fill="{Y}"/>' + car(525, 148, W)
    b += f'<circle cx="800" cy="470" r="30" fill="#8A5A3C"/><path d="M768 462Q800 420 832 462L842 466H762Z" fill="{Y}"/><path d="M740 640V560Q744 506 800 504T860 560V640Z" fill="#2C89A8"/><path d="M752 540L716 440L742 396" stroke="#2C89A8" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M742 412V384" stroke="{G}" stroke-width="12"/><path d="M846 540L880 600" stroke="#2C89A8" stroke-width="26" stroke-linecap="round"/>'
    b += "".join(f'<g transform="translate({x} {y})">{wheel(0,0,46)}</g>' for x, y in ((1010, 610), (960, 640))) + f'<path d="M560 0V60H640V0M900 0V60H980V0" stroke="{N}" stroke-width="5" fill="none"/><rect x="540" y="56" width="120" height="16" fill="{Y}"/><rect x="880" y="56" width="120" height="16" fill="{Y}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 700"><title>Mechanic working under a car on a lift</title>{b}</svg>'
def road():
    b = f'<rect width="1200" height="700" fill="#BFE0E8"/><circle cx="960" cy="150" r="70" fill="{Y}"/><path d="M0 430Q300 300 640 400T1200 360V700H0Z" fill="#7FAE8A"/><path d="M0 500H1200V700H0Z" fill="{N}"/>' + "".join(f'<rect x="{x}" y="596" width="110" height="12" fill="{W}"/>' for x in range(30, 1200, 200)) + car(330, 330, R)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 700"><title>Car on the road</title>{b}</svg>'
def fmap():
    b = f'<rect width="1200" height="700" fill="#E4EBE6"/>'
    r = random.Random(8)
    for x in range(20, 1200, 118):
        for y in range(20, 700, 108): b += f'<rect x="{x+r.randint(0,14)}" y="{y+r.randint(0,12)}" width="{r.randint(50,90)}" height="{r.randint(44,76)}" fill="#CFD9D3"/>'
    b += f'<path d="M-20 560C240 520 340 640 620 560S980 380 1220 420" stroke="#8CC3D6" stroke-width="56" fill="none"/>'
    for d in ("M0 250H1200", "M360 0V700", "M820 0V700", "M0 700L700 0"): b += f'<path d="{d}" stroke="#fff" stroke-width="34"/>'
    b += f'<text x="980" y="258" font-family="Verdana,sans-serif" font-size="24" fill="{N}">Mill Road</text><text x="60" y="258" font-family="Verdana,sans-serif" font-size="24" fill="{N}">Mill Road</text><text x="960" y="425" font-family="Verdana,sans-serif" font-size="22" fill="#1F6F8B">River Brook</text>'
    b += f'<path d="M600 236C540 160 545 90 600 84S660 160 600 236Z" fill="{R}"/><circle cx="600" cy="134" r="20" fill="#fff"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 700"><title>Map: Mill Road between two crossings, north of the river</title>{b}</svg>'
if __name__ == "__main__":
    for n, s in (("workshop", workshop()), ("road", road()), ("map", fmap())): (D / f"after/img/{n}.svg").write_text(s, encoding="utf8")
