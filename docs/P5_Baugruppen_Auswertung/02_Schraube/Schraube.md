---
icon: material/screw-lag
hide:
  - toc
sektion: Schrauben
title: Schrauben berechnen
order: 110
kurz: Warum die Schraube wenig abbekommt, Vorspannkraft und vier Arten, eine Schraube zu modellieren
thumb: images/Modellklassen.excalidraw.png
---

# :material-screw-lag: Schrauben berechnen

Eine Schraube wird beim Anziehen gedehnt und presst die Bauteile zusammen. Diese Vorspannkraft entscheidet darüber, wie die Verbindung auf eine Last im Betrieb reagiert. Zwei Dinge sind bei Schrauben anders als bei den bisherigen Bauteilen:

- Ob eine Schraube hält, liest man nicht an der größten Spannung im Farbbild ab. Man nimmt die Kraft in der Schraube aus der FE-Rechnung, teilt sie durch den Spannungsquerschnitt und vergleicht diese Nennspannung mit dem zulässigen Wert (Richtlinie VDI 2230).
- Vorspannen und Belasten sind zwei Schritte nacheinander. Die Reihenfolge zählt.

## Warum die Schraube so wenig abbekommt

<!-- verspannung-schalter:start -->
<div class="sg p5vs">
<style>
.sg{margin:1em auto;text-align:center}
.sg input{position:absolute;opacity:0;pointer-events:none}
.sg-schalter{display:flex;gap:1.2em;justify-content:center;flex-wrap:wrap;align-items:center;margin:3.2em 0 .4em}
.sg-schalter label{position:relative;display:inline-flex;align-items:center;gap:.5em;cursor:pointer;padding:.35em .8em;border:1px solid #E2E8EC;border-radius:6px;background:#F2F6F9;color:#022541;font-weight:600;user-select:none}
.sg-gruppe{display:inline-flex;align-items:center;gap:.35em}
.sg-gtitel{color:#022541;font-weight:600;margin-right:.2em}
.sg-knopf{position:relative;width:38px;height:20px;border-radius:10px;background:#BEC3C6;transition:background .2s}
.sg-knopf::after{content:"";position:absolute;top:2px;left:2px;width:16px;height:16px;border-radius:50%;background:#fff;transition:left .2s}
.sg-los{position:absolute;bottom:calc(100% + 6px);white-space:nowrap;color:#7A858B;font-weight:400;font-style:italic;visibility:hidden}
.sg-los.l{right:40%}
.sg-los.r{left:40%}
.sg-los svg{vertical-align:bottom}
@keyframes sg-puls{0%{box-shadow:0 0 0 0 rgba(0,158,227,.55)}70%{box-shadow:0 0 0 10px rgba(0,158,227,0)}100%{box-shadow:0 0 0 0 rgba(0,158,227,0)}}
.sg svg.sg-bild{max-width:100%;height:auto}
.sg-text{margin:.2em 0 0;min-height:3em}
.sg-text>span{display:none}
.p5vs{max-width:850px}
#p5vs-v:checked~.sg-schalter label[for=p5vs-v] .sg-knopf{background:#009EE3}
#p5vs-v:checked~.sg-schalter label[for=p5vs-v] .sg-knopf::after{left:20px}
#p5vs-v:focus-visible~.sg-schalter label[for=p5vs-v]{outline:2px solid #009EE3}
#p5vs-f0:checked~.sg-schalter label[for=p5vs-f0]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5vs-f10:checked~.sg-schalter label[for=p5vs-f10]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5vs-f40:checked~.sg-schalter label[for=p5vs-f40]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5vs-f40:focus-visible~.sg-schalter label[for=p5vs-f40]{outline:2px solid #009EE3}
#p5vs-v:checked~#p5vs-f0:checked~.sg-schalter .p5vs-h0{visibility:visible}
#p5vs-v:checked~#p5vs-f0:checked~.sg-schalter label[for=p5vs-f10]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
#p5vs-v:checked~#p5vs-f10:checked~.sg-schalter .p5vs-h1{visibility:visible}
#p5vs-v:checked~#p5vs-f10:checked~.sg-schalter label[for=p5vs-f40]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
#p5vs-v:checked~#p5vs-f40:checked~.sg-schalter .p5vs-h2{visibility:visible}
#p5vs-v:checked~#p5vs-f40:checked~.sg-schalter label[for=p5vs-v]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
.p5vs .p5vs-f10{display:none}
#p5vs-f10:checked~svg .p5vs-f10,#p5vs-f10:checked~.sg-text .p5vs-f10{display:inline}
.p5vs .p5vs-f40{display:none}
#p5vs-f40:checked~svg .p5vs-f40,#p5vs-f40:checked~.sg-text .p5vs-f40{display:inline}
.p5vs .p5vs-s1{display:none}
#p5vs-v:checked~#p5vs-f0:checked~svg .p5vs-s1,#p5vs-v:checked~#p5vs-f0:checked~.sg-text .p5vs-s1{display:inline}
.p5vs .p5vs-s2{display:none}
#p5vs-v:checked~#p5vs-f10:checked~svg .p5vs-s2,#p5vs-v:checked~#p5vs-f10:checked~.sg-text .p5vs-s2{display:inline}
.p5vs .p5vs-s3{display:none}
#p5vs-v:checked~#p5vs-f40:checked~svg .p5vs-s3,#p5vs-v:checked~#p5vs-f40:checked~.sg-text .p5vs-s3{display:inline}
.p5vs .p5vs-s4{display:none}
#p5vs-v:not(:checked)~#p5vs-f0:checked~svg .p5vs-s4,#p5vs-v:not(:checked)~#p5vs-f0:checked~.sg-text .p5vs-s4{display:inline}
.p5vs .p5vs-s5{display:none}
#p5vs-v:not(:checked)~#p5vs-f10:checked~svg .p5vs-s5,#p5vs-v:not(:checked)~#p5vs-f10:checked~.sg-text .p5vs-s5{display:inline}
.p5vs .p5vs-s6{display:none}
#p5vs-v:not(:checked)~#p5vs-f40:checked~svg .p5vs-s6,#p5vs-v:not(:checked)~#p5vs-f40:checked~.sg-text .p5vs-s6{display:inline}
#p5vs-v:checked~#p5vs-f0:checked~svg{--fs:0.7400;--fkb:0.7400;--fk:1;--sp:0}
#p5vs-v:checked~#p5vs-f10:checked~svg{--fs:0.7825;--fkb:0.5325;--fk:1;--sp:0}
#p5vs-v:checked~#p5vs-f40:checked~svg{--fs:1.0000;--fkb:0.0000;--fk:0;--sp:7}
#p5vs-v:not(:checked)~#p5vs-f0:checked~svg{--fs:0.0000;--fkb:0.0000;--fk:0;--sp:0}
#p5vs-v:not(:checked)~#p5vs-f10:checked~svg{--fs:0.2500;--fkb:0.0000;--fk:0;--sp:5.0}
#p5vs-v:not(:checked)~#p5vs-f40:checked~svg{--fs:1.0000;--fkb:0.0000;--fk:0;--sp:11.0}
</style>
<input type="checkbox" id="p5vs-v" checked>
<input type="radio" name="p5vs-f0" id="p5vs-f0" checked>
<input type="radio" name="p5vs-f0" id="p5vs-f10">
<input type="radio" name="p5vs-f0" id="p5vs-f40">
<div class="sg-schalter">
<label for="p5vs-v"><span class="sg-los r p5vs-h2"><svg viewBox="0 0 34 30" width="34" height="30" style="transform:scaleX(-1)"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg>Jetzt die Vorspannung ausschalten</span><span class="sg-knopf"></span>Vorspannung 29 600 N</label>
<span class="sg-gruppe"><span class="sg-gtitel">Betriebskraft</span><label for="p5vs-f0">0 N</label><label for="p5vs-f10"><span class="sg-los l p5vs-h0">Zum Ausprobieren hier klicken<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span>10 000 N</label><label for="p5vs-f40"><span class="sg-los r p5vs-h1"><svg viewBox="0 0 34 30" width="34" height="30" style="transform:scaleX(-1)"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg>Jetzt 40 000 N</span>40 000 N</label></span>
</div>
<svg class="sg-bild" viewBox="0 0 850 330" width="850" role="img" aria-label="Zwei Platten mit einer Schraube, daneben zwei Balken für die Kraft in der Schraube und die Klemmkraft in der Fuge. Vorgespannt ohne Last: beide 29 600 N. Mit 10 000 N Betriebskraft: Schraube 31 300 N, Klemmkraft 21 300 N. Mit 40 000 N: Klemmkraft null, die Fuge klafft, Schraube 40 000 N. Ohne Vorspannung trägt die Schraube immer die ganze Betriebskraft.">
<defs><marker id="p5vs-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5vs-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<rect x="193" y="100" width="14" height="120" fill="#004699"/>
<g style="transform:translateY(calc(var(--sp,0) * -1px));transition:transform .5s">
<rect x="70" y="110" width="123" height="50" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="207" y="110" width="123" height="50" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="178" y="95" width="44" height="15" rx="2" fill="#004699"/>
<g class="p5vs-f10"><line x1="105" y1="105" x2="105" y2="80" stroke="#E53009" stroke-width="3" marker-end="url(#p5vs-pr)"/></g>
<g class="p5vs-f40"><line x1="105" y1="105" x2="105" y2="48" stroke="#E53009" stroke-width="4" marker-end="url(#p5vs-pr)"/></g>
<g class="p5vs-f10"><line x1="295" y1="105" x2="295" y2="80" stroke="#E53009" stroke-width="3" marker-end="url(#p5vs-pr)"/></g>
<g class="p5vs-f40"><line x1="295" y1="105" x2="295" y2="48" stroke="#E53009" stroke-width="4" marker-end="url(#p5vs-pr)"/></g>
</g>
<g style="transform:translateY(calc(var(--sp,0) * 1px));transition:transform .5s">
<rect x="70" y="160" width="123" height="50" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<rect x="207" y="160" width="123" height="50" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<rect x="178" y="210" width="44" height="15" rx="2" fill="#004699"/>
<g class="p5vs-f10"><line x1="105" y1="215" x2="105" y2="240" stroke="#E53009" stroke-width="3" marker-end="url(#p5vs-pr)"/></g>
<g class="p5vs-f40"><line x1="105" y1="215" x2="105" y2="272" stroke="#E53009" stroke-width="4" marker-end="url(#p5vs-pr)"/></g>
<g class="p5vs-f10"><line x1="295" y1="215" x2="295" y2="240" stroke="#E53009" stroke-width="3" marker-end="url(#p5vs-pr)"/></g>
<g class="p5vs-f40"><line x1="295" y1="215" x2="295" y2="272" stroke="#E53009" stroke-width="4" marker-end="url(#p5vs-pr)"/></g>
</g>
<line x1="72" y1="160" x2="191" y2="160" stroke="#009EE3" stroke-width="5" stroke-linecap="round" style="opacity:var(--fk,0);transition:opacity .5s"/>
<line x1="209" y1="160" x2="328" y2="160" stroke="#009EE3" stroke-width="5" stroke-linecap="round" style="opacity:var(--fk,0);transition:opacity .5s"/>
<text class="p5vs-f10" x="200" y="302" text-anchor="middle" font-size="16" fill="#E53009">Betriebskraft zieht die Platten auseinander</text>
<text class="p5vs-f40" x="200" y="302" text-anchor="middle" font-size="16" fill="#E53009">Betriebskraft zieht die Platten auseinander</text>
<line x1="440" y1="276" x2="690" y2="276" stroke="#2E3639" stroke-width="1.5"/>
<rect x="470" y="76" width="70" height="200" fill="#004699" style="transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(var(--fs,0));transition:transform .5s"/>
<rect x="590" y="76" width="70" height="200" fill="#009EE3" style="transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(var(--fkb,0));transition:transform .5s"/>
<line x1="440" y1="128.0" x2="690" y2="128.0" stroke="#022541" stroke-width="1.5" stroke-dasharray="6 5"/>
<text x="696" y="126.0" font-size="15" fill="#022541">Vorspannkraft</text><text x="696" y="144.0" font-size="15" fill="#022541">29 600 N</text>
<text x="505" y="296" text-anchor="middle" font-size="16" font-weight="600" fill="#004699">Kraft in der</text>
<text x="505" y="314" text-anchor="middle" font-size="16" font-weight="600" fill="#004699">Schraube</text>
<text x="625" y="296" text-anchor="middle" font-size="16" font-weight="600" fill="#009EE3">Klemmkraft</text>
<text x="625" y="314" text-anchor="middle" font-size="16" font-weight="600" fill="#009EE3">in der Fuge</text>
<g class="p5vs-s1" font-size="17" font-weight="700" text-anchor="middle">
<text x="505" y="120.0" fill="#004699">29 600 N</text>
<text x="625" y="120.0" fill="#009EE3">29 600 N</text>
</g>
<g class="p5vs-s2" font-size="17" font-weight="700" text-anchor="middle">
<text x="505" y="111.5" fill="#004699">31 300 N</text>
<text x="625" y="161.5" fill="#009EE3">21 300 N</text>
</g>
<g class="p5vs-s3" font-size="17" font-weight="700" text-anchor="middle">
<text x="505" y="68.0" fill="#004699">40 000 N</text>
<text x="625" y="268.0" fill="#E53009">0 N</text>
</g>
<g class="p5vs-s4" font-size="17" font-weight="700" text-anchor="middle">
<text x="505" y="268.0" fill="#004699">0 N</text>
<text x="625" y="268.0" fill="#E53009">0 N</text>
</g>
<g class="p5vs-s5" font-size="17" font-weight="700" text-anchor="middle">
<text x="505" y="218.0" fill="#004699">10 000 N</text>
<text x="625" y="268.0" fill="#E53009">0 N</text>
</g>
<g class="p5vs-s6" font-size="17" font-weight="700" text-anchor="middle">
<text x="505" y="68.0" fill="#004699">40 000 N</text>
<text x="625" y="268.0" fill="#E53009">0 N</text>
</g>
<g class="p5vs-s2" fill="#7A858B" font-size="16" font-style="italic"><text x="452" y="46" text-anchor="start">Von 10 000 N kommen nur</text><text x="452" y="65" text-anchor="start">1700 N in der Schraube an</text><path d="M440,62 Q452,84 468,121.5" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vs-pn)"/></g>
<g class="p5vs-s2" fill="#7A858B" font-size="16" font-style="italic"><text x="672" y="196" text-anchor="start">8300 N entlasten</text><text x="672" y="215" text-anchor="start">die Fuge</text><path d="M668,196 Q650,180 652,165.5" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vs-pn)"/></g>
<g class="p5vs-s3" fill="#7A858B" font-size="16" font-style="italic"><text x="672" y="226" text-anchor="start">Klemmkraft null:</text><text x="672" y="245" text-anchor="start">Die Fuge klafft</text><path d="M668,238 Q650,262 662,272" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vs-pn)"/></g>
<g class="p5vs-s3" fill="#7A858B" font-size="16" font-style="italic"><text x="566" y="40" text-anchor="start">Die Schraube trägt jetzt</text><text x="566" y="59" text-anchor="start">die ganze Betriebskraft</text><path d="M562,48 Q552,60 543,84" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vs-pn)"/></g>
<g class="p5vs-s5" fill="#7A858B" font-size="16" font-style="italic"><text x="672" y="226" text-anchor="start">Ohne Vorspannung:</text><text x="672" y="245" text-anchor="start">Die Fuge klafft sofort</text><path d="M668,238 Q650,262 662,272" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vs-pn)"/></g>
<g class="p5vs-s6" fill="#7A858B" font-size="16" font-style="italic"><text x="672" y="226" text-anchor="start">Ohne Vorspannung:</text><text x="672" y="245" text-anchor="start">Die Fuge klafft sofort</text><path d="M668,238 Q650,262 662,272" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vs-pn)"/></g>
<g class="p5vs-s1" fill="#7A858B" font-size="16" font-style="italic"><text x="20" y="40" text-anchor="start">Die Fuge drückt</text><text x="20" y="59" text-anchor="start">mit 29 600 N zusammen</text><path d="M60,64 Q70,110 100,154" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vs-pn)"/></g>
</g>
</svg>
<p class="sg-text">
<span class="p5vs-s1"><strong>Vorgespannt, keine Last:</strong> Die Schraube zieht mit 29 600 N, die Fuge drückt mit derselben Kraft.</span>
<span class="p5vs-s2"><strong>Vorgespannt, 10 000 N:</strong> Der größte Teil der Betriebskraft entlastet die Fuge, die Schraube merkt wenig.</span>
<span class="p5vs-s3"><strong>Vorgespannt, 40 000 N:</strong> Die Betriebskraft ist größer als die Klemmkraft hergibt (Grenze hier 35 700 N). <span style="color:#E53009">Die Fuge klafft</span>, die Schraube trägt alles.</span>
<span class="p5vs-s4"><strong>Nicht vorgespannt, keine Last:</strong> Schraube und Fuge sind kraftfrei.</span>
<span class="p5vs-s5"><strong>Nicht vorgespannt, 10 000 N:</strong> <span style="color:#E53009">Die Fuge klafft sofort</span>, die Schraube trägt die ganze Betriebskraft.</span>
<span class="p5vs-s6"><strong>Nicht vorgespannt, 40 000 N:</strong> <span style="color:#E53009">Die Fuge klafft</span>, die Schraube trägt 40 000 N wie mit Vorspannung, aber jede Laständerung kommt voll in der Schraube an.</span>
</p>
</div>
<!-- verspannung-schalter:ende -->

- Die Schraube ist eine weiche Zugfeder, die verspannten Platten sind eine steife Druckfeder.
- Eine Betriebskraft, die die Platten auseinanderzieht, teilt sich auf beide Federn auf. Der größere Teil entlastet die steifen Platten, nur der kleinere Teil kommt in der Schraube an.

!!! tip "Erkenntnis"
    Wenn eine Schraube vorgespannt ist und die Fuge zu bleibt, dann kommt nur ein kleiner Teil der Betriebskraft in der Schraube an. Wenn die Fuge klafft, dann trägt die Schraube alles. Am [Flanschrohr](Vorspannung.md) sehen Sie gleich, was passiert, wenn die Last neben der Schraube angreift.

    Wenn die Schraube im Bauteil vorgespannt ist, dann muss die Vorspannkraft mit ihrem wirklichen Wert auch im Modell stehen. Sonst stimmen Schraubenkraft, Spalt und Spannungen in der Rechnung nicht.

## Wie groß ist die Vorspannkraft?

Die Vorspannkraft steht in Tabellen der Schraubenhersteller, zusammen mit dem Anziehdrehmoment. Für die Festigkeitsklasse 8.8 und eine Reibungszahl von 0,12 in Gewinde und Kopfauflage:

| Schraube | Spannungsquerschnitt | Vorspannkraft | Anziehdrehmoment |
|---|---|---|---|
| M8 | 36,6 mm² | 18 600 N | 24,6 Nm |
| M10 | 58,0 mm² | 29 600 N | 48 Nm |

## Vier Arten, eine Schraube zu modellieren

<figure style="text-align:center;max-width:900px;margin:1em auto;">
  <img src="../images/Modellklassen.excalidraw.png" alt="Vier Modellklassen: ohne Schraube mit Bonded, Schraube als Balken, Schraube als Volumenkörper ohne Gewinde, Schraube mit Gewinde" width="900">
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:.8em;text-align:center;font-size:.85em;line-height:1.35;padding:0 1%;">
  <div><strong>Nehmen:</strong> Wenn nur interessiert, wie sich die Baugruppe als Ganzes verformt<br><span style="color:#7A858B">Am Flanschrohr: „Ein Stück“, „Alles verklebt“</span></div>
  <div><strong>Nehmen:</strong> Wenn die Schraubenkraft gesucht ist<br><span style="color:#7A858B">Am Flanschrohr: „Schraube als Balken“</span></div>
  <div><strong>Nehmen:</strong> Wenn zusätzlich interessiert, ob die Fuge klafft oder rutscht<br><span style="color:#7A858B">Am Flanschrohr: „Schraube liegt auf“, „Schraube vorgespannt“</span></div>
  <div><strong>Nehmen:</strong> Ausnahme: sehr feines Netz, lange Rechenzeit, für den Nachweis nicht nötig<br><span style="color:#7A858B">Am Flanschrohr: kommt nicht vor</span></div>
  </div>
  <figcaption>Die vier Modellklassen der VDI 2230 Blatt 2. Klasse II und III können die Vorspannung abbilden.</figcaption>
</figure>

!!! info "Zusatz: Kraft quer zur Schraube"
    <svg viewBox="0 0 830 300" width="830" style="max-width:100%;height:auto;display:block;margin:.6em auto" role="img" aria-label="Zwei Platten mit einer Schraube, Querkraft zieht die obere Platte nach rechts und die untere nach links. Links haftet die Fuge: Die Reibung in der Fuge trägt die Querkraft, der Schaft hat Spiel in der Bohrung. Rechts rutscht die Fuge: Der Schaft liegt oben und unten an der Bohrung an und trägt die Querkraft.">
    <defs><marker id="p5qk-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
    <g font-family="Source Sans Pro, sans-serif">
    <rect x="193" y="100" width="14" height="120" fill="#004699"/>
    <rect x="60" y="110" width="129" height="50" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="211" y="110" width="129" height="50" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="60" y="160" width="129" height="50" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="211" y="160" width="129" height="50" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="178" y="95" width="44" height="15" rx="2" fill="#004699"/>
    <rect x="178" y="210" width="44" height="15" rx="2" fill="#004699"/>
    <line x1="63" y1="160" x2="186" y2="160" stroke="#009EE3" stroke-width="5" stroke-linecap="round"/>
    <line x1="214" y1="160" x2="337" y2="160" stroke="#009EE3" stroke-width="5" stroke-linecap="round"/>
    <line x1="347" y1="135" x2="392" y2="135" stroke="#E53009" stroke-width="3" marker-end="url(#p5qk-pr)"/>
    <line x1="53" y1="185" x2="8" y2="185" stroke="#E53009" stroke-width="3" marker-end="url(#p5qk-pr)"/>
    <text x="200" y="40" text-anchor="middle" font-size="19" font-weight="600" fill="#022541">Fuge haftet</text>
    <path d="M250,74 Q228,76 212,126" fill="none" stroke="#7A858B" stroke-width="1.5"/>
    <text x="256" y="79" font-size="15" fill="#7A858B">Spiel: Schaft frei</text>
    <text x="200" y="262" text-anchor="middle" font-size="16" font-weight="600" fill="#009EE3">Die Reibung in der Fuge</text>
    <text x="200" y="282" text-anchor="middle" font-size="16" font-weight="600" fill="#009EE3">trägt die Querkraft</text>
    <rect x="623" y="100" width="14" height="120" fill="#004699"/>
    <rect x="494" y="110" width="129" height="50" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="645" y="110" width="129" height="50" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="486" y="160" width="129" height="50" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="637" y="160" width="129" height="50" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
    <rect x="608" y="95" width="44" height="15" rx="2" fill="#004699"/>
    <rect x="608" y="210" width="44" height="15" rx="2" fill="#004699"/>
    <circle cx="623" cy="135" r="7" fill="none" stroke="#E53009" stroke-width="2.5"/>
    <circle cx="637" cy="185" r="7" fill="none" stroke="#E53009" stroke-width="2.5"/>
    <line x1="781" y1="135" x2="822" y2="135" stroke="#E53009" stroke-width="3" marker-end="url(#p5qk-pr)"/>
    <line x1="479" y1="185" x2="438" y2="185" stroke="#E53009" stroke-width="3" marker-end="url(#p5qk-pr)"/>
    <text x="630" y="40" text-anchor="middle" font-size="19" font-weight="600" fill="#022541">Fuge rutscht</text>
    <path d="M680,74 Q644,80 629,128" fill="none" stroke="#7A858B" stroke-width="1.5"/>
    <text x="686" y="79" font-size="15" fill="#7A858B">Schaft liegt an</text>
    <text x="630" y="262" text-anchor="middle" font-size="16" font-weight="600" fill="#E53009">Der Schaft trägt die Querkraft,</text>
    <text x="630" y="282" text-anchor="middle" font-size="16" font-weight="600" fill="#E53009">Kontakt Schaft und Bohrung nötig</text>
    </g>
    </svg>

    - Wenn die Schraube vorgespannt ist und die Fuge haftet, dann trägt die Reibung in der Fuge die Querkraft. Der Schaft hat Spiel in der Bohrung und bekommt keine Querkraft ab. Ob die Vorspannkraft dafür reicht, weist man mit der Richtlinie VDI 2230 nach.
    - Im Modell reichen dafür die Vorspannung und ein Kontakt `Frictional` (Reibung) in der Fuge. Ob die Fuge haftet, zeigt im `Contact Tool` das Ergebnis `Status`: `Sticking` heißt haften, `Sliding` heißt rutschen.
    - Wenn die Fuge rutscht, dann legt sich der Schaft an die Bohrung an. Erst dann braucht das Modell auch einen Kontakt zwischen Schaft und Bohrung, der das Spiel der Bohrung abbildet (VDI 2230 Blatt 2). Eine Passschraube sitzt ohne Spiel und trägt die Querkraft immer über den Schaft, auch sie braucht diesen Kontakt.

!!! warning "Spannungsspitzen an der Schraube sind kein Nachweis"
    Unter dem Kopf und an der Mutter zeigt das Farbbild hohe Spannungen, die vom Netz abhängen. Wenn eine Schraube nachgewiesen werden soll, dann mit der Schraubenkraft aus der FE-Rechnung, geteilt durch den Spannungsquerschnitt, und den Formeln der Richtlinie.
