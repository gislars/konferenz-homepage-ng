"""Messungen in Chromium: Handy-Ansicht, Kontrast hell und dunkel, Tippziele, Schriftbild, Bildgrößen."""

from collections import defaultdict
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from pruefung.basis import fund, HANDY_DETAIL, HANDY_GROESSEN, KONTRAST_GROSS, KONTRAST_MIN

MESSUNG = r"""
<!doctype html><meta charset="utf-8"><pre id="ergebnis">läuft</pre>
<script>
const SEITEN = __SEITEN__, GROESSEN = __GROESSEN__, DETAIL = __DETAIL__, MIN = __MIN__, GROSS = __GROSS__;
function lum(c){
  const v=c.match(/[\d.]+/g).slice(0,3).map(x=>{x/=255;return x<=0.03928?x/12.92:Math.pow((x+0.055)/1.055,2.4)});
  return 0.2126*v[0]+0.7152*v[1]+0.0722*v[2];
}
function farbe(c){const a=c.match(/[\d.]+/g).map(Number);return [a[0],a[1],a[2],a.length>3?a[3]:1];}
function hintergrund(el){ // halbtransparente Flächen auf den Untergrund rechnen
  const schichten=[];
  for(let e=el;e;e=e.parentElement){const cs=getComputedStyle(e);const f=farbe(cs.backgroundColor);
    if(f[3]>0) schichten.push(f); if(f[3]>=0.99) break;
    if(cs.backgroundImage!=='none' && !schichten.length) return null;}
  let [r,g,b]=[255,255,255];
  for(const [r2,g2,b2,a] of schichten.reverse()){r=r2*a+r*(1-a);g=g2*a+g*(1-a);b=b2*a+b*(1-a);}
  return `rgb(${Math.round(r)}, ${Math.round(g)}, ${Math.round(b)})`;}
async function messen(seite, breite, hoehe){
  const f=document.createElement('iframe'); f.style.cssText=`width:${breite}px;height:${hoehe}px;border:0`;
  f.src=seite; document.body.appendChild(f); await new Promise(r=>{f.onload=r; setTimeout(r,8000)});
  await new Promise(r=>setTimeout(r,200));
  const d=f.contentDocument, erg={zuBreit:null, kontrast:[], klein:[], stile:[], hoehe:hoehe};
  // Wo beginnt der Inhalt? Steht davor zu viel (Kopf, Menü), sieht man nach dem Seitenwechsel nur das Menü
  const m=d.querySelector('main'); erg.inhaltOben=m?Math.round(m.getBoundingClientRect().top):null;
  // Kopfzeile (ADR 0031): im Hochformat mitlaufend, im Querformat statisch; Sprungziele nicht unter dem Kopf
  const leiste=d.querySelector('.leiste'), w=f.contentWindow, warte=()=>new Promise(r=>setTimeout(r,50));
  if(leiste && breite<=900){
    erg.kopf={pos:getComputedStyle(leiste).position, soll:hoehe>=breite};
    if(erg.kopf.soll && d.documentElement.scrollHeight>2*hoehe){
      w.scrollTo(0,d.documentElement.scrollHeight/2); await warte();
      const k=d.querySelector('.menue__knopf'), r=k&&k.getBoundingClientRect();
      erg.kopf.knopfSichtbar=!!r&&r.height>0&&r.top>=0&&r.bottom<=hoehe;
      erg.kopf.h=Math.round(leiste.getBoundingClientRect().height);
      erg.kopf.verdeckt=[];
      for(const a of d.querySelectorAll('.toc--handy a[href^="#"]')){
        const z=d.getElementById(decodeURIComponent(a.hash.slice(1))); if(!z)continue;
        z.scrollIntoView(); await warte();
        const t=Math.round(z.getBoundingClientRect().top), u=Math.round(leiste.getBoundingClientRect().bottom);
        if(t<u-1) erg.kopf.verdeckt.push(`„${a.textContent.trim().slice(0,30)}“ (${t} px, Kopf bis ${u} px)`);
      }
      w.scrollTo(0,0); await warte();
    }
  }
  if(d.documentElement.scrollWidth>breite+1){
    const grund=[];
    for(const e of d.querySelectorAll('img, table, iframe, video, pre, svg, pretalx-schedule'))
      if(e.getBoundingClientRect().width>breite) grund.push(e.tagName.toLowerCase()+' '
        +(e.getAttribute('src')||'').split('/').pop()+' '+Math.round(e.getBoundingClientRect().width)+' px');
    // Innerstes Element, das über den rechten Rand ragt, mit seinem Text (z. B. eine zu lange Preisangabe)
    if(!grund.length){
      const raus=[...d.body.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();
        return r.width>0&&r.right>breite+1&&getComputedStyle(e).position!=='fixed';});
      for(const e of raus.filter(e=>!raus.some(k=>k!==e&&e.contains(k))).slice(0,2))
        grund.push('„'+e.textContent.trim().replace(/\s+/g,' ').slice(0,60)+'“ ragt über den Rand');
    }
    if(!grund.length){
      const w=d.createTreeWalker(d.body,NodeFilter.SHOW_TEXT); let lang='';
      while(w.nextNode()){ if(/^(SCRIPT|STYLE|NOSCRIPT)$/.test(w.currentNode.parentElement.tagName)) continue;
        for(const t of w.currentNode.textContent.split(/\s+/)) if(t.length>lang.length) lang=t; }
      if(lang.length>22) grund.push('langes Wort „'+lang.slice(0,60)+'“');
    }
    erg.zuBreit={breite:d.documentElement.scrollWidth, elemente:grund.slice(0,3)};
  }
  if(breite===DETAIL){
    // Bilder: alle laden (auch loading="lazy"), dann ausgelieferte mit angezeigter Breite vergleichen
    for(const i of d.images) i.loading='eager';
    await Promise.all([...d.images].map(i=>i.complete?0:new Promise(r=>{i.onload=i.onerror=r; setTimeout(r,4000)})));
    erg.bilder=[];
    for(const i of d.images){
      const r=i.getBoundingClientRect(), quelle=i.currentSrc||i.src;
      if(!r.width||!i.naturalWidth||/\.svg($|\?)/i.test(quelle))continue;
      if(i.naturalWidth>300&&i.naturalWidth>3*r.width) erg.bilder.push(
        `${decodeURIComponent(quelle.split('/').pop())}: ${i.naturalWidth} px ausgeliefert, `
        +`${Math.round(r.width)} px angezeigt`);
    }
    // Kontrast hell und dunkel (Dunkelmodus: data-farbe="dunkel", Farben in site.css);
    // danach wieder hell für das Schriftbild
    const gesehen=new Set();
    for(const modus of ['hell','dunkel']){
      d.documentElement.dataset.farbe=modus;
      for(const e of d.querySelectorAll('body *')){
        if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;
        const r=e.getBoundingClientRect(); if(!r.width||!r.height)continue;
        const cs=getComputedStyle(e); if(cs.visibility==='hidden'||+cs.opacity===0)continue;
        const bg=hintergrund(e); if(!bg)continue;
        const l1=lum(cs.color),l2=lum(bg),k=(Math.max(l1,l2)+0.05)/(Math.min(l1,l2)+0.05);
        const px=parseFloat(cs.fontSize),gross=px>=24||(px>=18.66&&+cs.fontWeight>=700);
        if(k<(gross?GROSS:MIN)){const key=modus+cs.color+bg+gross;if(gesehen.has(key))continue;gesehen.add(key);
          erg.kontrast.push(`${modus==='dunkel'?'im Dunkelmodus ':''}${k.toFixed(2)}:1 bei ${e.tagName.toLowerCase()}`
            +`${e.className?'.'+String(e.className).split(' ')[0]:''} „${e.textContent.trim().slice(0,30)}“`
            +` (${cs.color} auf ${bg})`);}
      }
    }
    d.documentElement.dataset.farbe='hell';
    // Schriftbild: Größe, Schnitt, Farbe jedes sichtbaren Textes (ohne fremde Widgets)
    const rs=getComputedStyle(d.documentElement), skala={}, farben={};
    // Stufen in Pixeln, wie der Browser sie aus rem ausrechnet (gleich gerundet wie die gemessenen Texte)
    for(const n of ['xs','s','m','l','xl','xxl','xxxl']){if(!rs.getPropertyValue('--text-'+n).trim())continue;
      const t=d.createElement('i');t.style.fontSize=`var(--text-${n})`;d.body.appendChild(t);
      skala[Math.round(parseFloat(getComputedStyle(t).fontSize)*10)/10]=n;t.remove();}
    for(const n of ['ink','stone','orange-text','surface','hinweis-text','auf-orange']){
      const v=rs.getPropertyValue('--'+n).trim();
      if(v){
        const t=d.createElement('i');t.style.color=v;d.body.appendChild(t);
        farben[getComputedStyle(t).color]=n;t.remove();
      }
    }
    erg.skala=Object.keys(skala); erg.farben=Object.values(farben);
    for(const e of d.querySelectorAll('body *')){
      if(e.closest('pretalx-schedule, pretix-widget, iframe, noscript, script, style, .foto-nachweis'))continue;
      if(![...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()))continue;
      const r=e.getBoundingClientRect(); if(!r.width||!r.height)continue;
      const cs=getComputedStyle(e); if(cs.visibility==='hidden')continue;
      const px=Math.round(parseFloat(cs.fontSize)*10)/10;
      erg.stile.push({px, w:+cs.fontWeight>=600?'fett':'normal', st:cs.fontStyle==='italic'?'kursiv':'',
        farbe:farben[cs.color]||cs.color,
        ok_px: px in skala, ok_farbe: cs.color in farben,
        wo: e.tagName.toLowerCase()
          +(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\s+/)[0]:''),
        text:e.textContent.trim().replace(/\s+/g,' ').slice(0,30)});
    }
    for(const e of d.querySelectorAll('a, button, input, summary')){
      const r=e.getBoundingClientRect(); if(!r.width||getComputedStyle(e).display==='inline')continue;
      if(r.height<24||r.width<24) erg.klein.push(
        `${e.tagName.toLowerCase()} „${e.textContent.trim().slice(0,30)}“ `
        +`${Math.round(r.width)}×${Math.round(r.height)} px`);
    }
  }
  f.remove(); return erg;
}
(async()=>{const alle={};for(const s of SEITEN){for(const [b,h] of GROESSEN){alle[s+'@'+b]=await messen(s,b,h);}}
document.getElementById('ergebnis').textContent=JSON.stringify(alle);})();
</script>
"""


def chromium():
    """Pfad zu Chromium oder Chrome, oder None."""
    for n in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable", "chrome"):
        if shutil.which(n):
            return shutil.which(n)
    return None


def pruefe_browser(ziel, port, seiten, stile_zeigen=False):
    """Seiten in Chromium messen: Handy-Ansicht, Kontrast, Tippziele und Schriftgrößen."""
    prog = chromium()
    if not prog:
        fund(
            "Hinweis",
            "chromium",
            "handy",
            "Chromium/Chrome nicht gefunden: Handy-Ansicht, Kontrast, Tippziele und gemessene Schriftgrößen "
            "wurden NICHT geprüft. Für reine Textänderungen reicht das; bei Änderungen an CSS oder "
            "layouts/ Chromium oder Google Chrome installieren (z. B. sudo apt install chromium). Auf GitHub läuft die "
            "volle Prüfung.",
        )
        return
    seiten = [s for s in seiten if not s.endswith(("404.html",))]
    harness = (
        MESSUNG.replace("__SEITEN__", json.dumps(seiten))
        .replace("__GROESSEN__", json.dumps(HANDY_GROESSEN))
        .replace("__DETAIL__", str(HANDY_DETAIL))
        .replace("__MIN__", str(KONTRAST_MIN))
        .replace("__GROSS__", str(KONTRAST_GROSS))
    )
    Path(ziel, "_messung.html").write_text(harness, encoding="utf-8")
    profil = tempfile.mkdtemp(prefix="pruefen-chromium-")
    cmd = [
        prog,
        "--headless",
        "--disable-gpu",
        f"--user-data-dir={profil}",
        "--window-size=1200,900",
        "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE 127.0.0.1",  # fremde Dienste nicht laden
        "--virtual-time-budget=600000",
        "--dump-dom",
        f"http://127.0.0.1:{port}/_messung.html",
    ]
    if os.environ.get("CI"):
        cmd.insert(1, "--no-sandbox")
    try:
        r = subprocess.run(cmd, check=False, capture_output=True, text=True, timeout=600)
    finally:
        shutil.rmtree(profil, ignore_errors=True)
    m = re.search(r'<pre id="ergebnis">(.*?)</pre>', r.stdout, re.DOTALL)
    if not m or m.group(1).strip() == "läuft":
        fund("Fehler", "chromium", "handy", "Messung lieferte kein Ergebnis")
        return
    breit = defaultdict(list)
    for schluessel, e in json.loads(html.unescape(m.group(1))).items():
        seite, breite = schluessel.rsplit("@", 1)
        if e["zuBreit"]:
            breit[seite].append((breite, e["zuBreit"]))
    for seite, liste in breit.items():
        b, z = liste[0]
        fund(
            "Fehler",
            seite,
            "handy",
            f"auf {' und '.join(x for x, _ in liste)} px breitem Bildschirm seitlich verschiebbar ({z['breite']} px); "
            f"Ursache: {'; '.join(z['elemente'])}",
        )
    for schluessel, e in json.loads(html.unescape(m.group(1))).items():
        seite, breite = schluessel.rsplit("@", 1)
        oben, hoehe = e.get("inhaltOben"), e.get("hoehe")
        # Nur bei üblicher Höhe: Auf sehr niedrigen Bildschirmen (große Systemschrift) füllen
        # Kopfzeile und Ticketstatus der Startseite
        # zwangsläufig mehr als die Hälfte; das ist gewollt, der Status ist dort die wichtigste Angabe
        if oben is not None and hoehe and hoehe >= 500 and oben > hoehe / 2:
            fund(
                "Warnung",
                seite,
                "handy",
                f"auf {breite}×{hoehe} px beginnt der Inhalt erst bei {oben} px (unter der Bildschirmmitte); "
                "vor <main> steht zu viel, z. B. Menü, Hinweise oder Status (layouts/partials/leiste.html, "
                "baseof.html)",
            )
        kopf = e.get("kopf")
        if kopf and hoehe:
            css = "assets/css/site.css, Block „Handy im Hochformat“"
            if kopf["soll"] and kopf["pos"] != "sticky":
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px läuft die Kopfzeile nicht mit (position: {kopf['pos']}); "
                    f"dann muss man auf langen Seiten für das Menü zurückscrollen ({css})",
                )
            elif not kopf["soll"] and kopf["pos"] in ("sticky", "fixed"):
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px (Querformat) läuft die Kopfzeile mit und nimmt zu viel Höhe weg ({css})",
                )
            if kopf.get("knopfSichtbar") is False:
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px ist der Menüknopf nach dem Scrollen nicht mehr zu sehen ({css})",
                )
            if kopf.get("h") and kopf["h"] > 0.15 * hoehe:
                fund(
                    "Warnung",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px ist die mitlaufende Kopfzeile {kopf['h']} px hoch "
                    f"(mehr als 15 % der Höhe); Kopfzeile schmaler halten (layouts/partials/leiste.html)",
                )
            for v in kopf.get("verdeckt", [])[:3]:
                fund(
                    "Fehler",
                    seite,
                    "handy",
                    f"auf {breite}×{hoehe} px landet das Sprungziel {v} unter der Kopfzeile; "
                    f"--kopf-h bzw. scroll-padding-top vergrößern ({css})",
                )
        for k in e["kontrast"]:
            fund("Fehler", seite, "kontrast", f"Kontrast {k}; nötig {KONTRAST_MIN}:1, große Schrift {KONTRAST_GROSS}:1")
        for k in e["klein"][:3]:
            fund("Warnung", seite, "tippziel", f"Tippziel kleiner als 24 px: {k}")
        for b in e.get("bilder", [])[:3]:
            fund(
                "Warnung",
                seite,
                "bild",
                f"Bild viel größer als angezeigt ({b}); in Vorlagen über layouts/partials/bild.html einbinden, "
                "sonst die Datei mit make bilder bzw. werkzeug/bild.py verkleinern",
            )
    schriftbild([e for e in json.loads(html.unescape(m.group(1))).items() if e[1].get("stile")], stile_zeigen)


def schriftbild(messungen, zeigen=False):
    """Einheitliche Gestaltung: jede Schriftgröße aus --text-*, jede Schriftfarbe aus der Palette in site.css."""
    kombis = defaultdict(lambda: [0, set()])
    abweichung = defaultdict(set)
    for schluessel, e in messungen:
        seite = schluessel.rsplit("@", 1)[0]
        for st in e["stile"]:
            k = (st["px"], st["w"], st["st"], st["farbe"])
            kombis[k][0] += 1
            kombis[k][1].add(f"{st['wo']} „{st['text']}“")
            if e["skala"] and not st["ok_px"]:
                abweichung[(st["wo"], f"Schriftgröße {st['px']} px")].add(seite)
            if e["farben"] and not st["ok_farbe"]:
                abweichung[(st["wo"], f"Schriftfarbe {st['farbe']}")].add(seite)
    for (wo, was), seiten in sorted(abweichung.items()):
        fund(
            "Fehler",
            min(seiten) + (f" (+{len(seiten) - 1} Seiten)" if len(seiten) > 1 else ""),
            "gestaltung",
            f"{wo}: {was} gehört nicht zur Skala in assets/css/site.css (--text-*, Farben --ink, --stone, "
            "--orange-text, in Hinweis-Boxen --hinweis-text)",
        )
    if zeigen:  # --stile: alle Kombinationen auflisten
        print("Schriftbild aller Seiten (Größe, Schnitt, Farbe: Anzahl, Beispiele)")
        for (px, w, st, farbe), (n, bsp) in sorted(kombis.items(), key=lambda x: (-x[0][0], x[0][1:])):
            print(f"  {px:>5} px {w:6} {st:6} {farbe:22} {n:5}×  " + "; ".join(sorted(bsp)[:3]))
