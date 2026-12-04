---
icon: material/hammer
hide:
  - toc
sektion: Ergebnisse prüfen und darstellen
title: Duktil oder spröde
order: 240
kurz: "Von Mises oder 1. Hauptspannung: welche Spannung zählt?"
thumb: ../01_Verbindungen/images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-hammer: Duktil oder spröde

Bisher haben Sie immer die Vergleichsspannung nach von Mises ausgewertet. Die passt zu Stahl. Ein spröder Werkstoff wie Grauguss versagt anders: Er reißt dort, wo die größte Zugspannung herrscht. Jetzt werten Sie das Flanschrohr aus „Schraube vorgespannt“ (4 MPa) für beide Werkstoffe aus.

## Zwei Arten zu versagen

<!-- festigkeit-schalter:start -->
<div class="sg p5fs">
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
.p5fs{max-width:780px}
#p5fs-du:checked~.sg-schalter label[for=p5fs-du]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5fs-sp:checked~.sg-schalter label[for=p5fs-sp]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5fs-sp:focus-visible~.sg-schalter label[for=p5fs-sp]{outline:2px solid #009EE3}
#p5fs-z:checked~.sg-schalter label[for=p5fs-z]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5fs-d:checked~.sg-schalter label[for=p5fs-d]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5fs-d:focus-visible~.sg-schalter label[for=p5fs-d]{outline:2px solid #009EE3}
#p5fs-du:checked~#p5fs-z:checked~.sg-schalter .p5fs-h0{visibility:visible}
#p5fs-du:checked~#p5fs-z:checked~.sg-schalter label[for=p5fs-sp]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
#p5fs-sp:checked~#p5fs-z:checked~.sg-schalter .p5fs-h1{visibility:visible}
#p5fs-sp:checked~#p5fs-z:checked~.sg-schalter label[for=p5fs-d]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
.p5fs .p5fs-duz{display:none}
#p5fs-du:checked~#p5fs-z:checked~svg .p5fs-duz,#p5fs-du:checked~#p5fs-z:checked~.sg-text .p5fs-duz{display:inline}
.p5fs .p5fs-dud{display:none}
#p5fs-du:checked~#p5fs-d:checked~svg .p5fs-dud,#p5fs-du:checked~#p5fs-d:checked~.sg-text .p5fs-dud{display:inline}
.p5fs .p5fs-spz{display:none}
#p5fs-sp:checked~#p5fs-z:checked~svg .p5fs-spz,#p5fs-sp:checked~#p5fs-z:checked~.sg-text .p5fs-spz{display:inline}
.p5fs .p5fs-spd{display:none}
#p5fs-sp:checked~#p5fs-d:checked~svg .p5fs-spd,#p5fs-sp:checked~#p5fs-d:checked~.sg-text .p5fs-spd{display:inline}
</style>
<input type="radio" name="p5fs-du" id="p5fs-du" checked>
<input type="radio" name="p5fs-du" id="p5fs-sp">
<input type="radio" name="p5fs-z" id="p5fs-z" checked>
<input type="radio" name="p5fs-z" id="p5fs-d">
<div class="sg-schalter">
<span class="sg-gruppe"><span class="sg-gtitel">Werkstoff</span><label for="p5fs-du">duktil (Stahl)</label><label for="p5fs-sp"><span class="sg-los l p5fs-h0">Zum Ausprobieren hier klicken<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span>spröde (Grauguss)</label></span>
<span class="sg-gruppe"><span class="sg-gtitel">Last</span><label for="p5fs-z">Zug</label><label for="p5fs-d"><span class="sg-los r p5fs-h1"><svg viewBox="0 0 34 30" width="34" height="30" style="transform:scaleX(-1)"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg>Jetzt Druck</span>Druck</label></span>
</div>
<svg class="sg-bild" viewBox="0 20 780 320" width="780" role="img" aria-label="Ein Stab unter Zug oder Druck, aus duktilem oder sprödem Werkstoff. Duktil: Der Stab fließt und bleibt verformt, unter Zug wie unter Druck, maßgebend ist die Vergleichsspannung nach von Mises gegen die Streckgrenze. Spröde unter Zug: Der Stab reißt quer zur Zugrichtung, maßgebend ist die größte Hauptspannung gegen die Zugfestigkeit, bei Grauguss 240 MPa. Spröde unter Druck: Der Stab hält, Druckfestigkeit 820 MPa.">
<defs><marker id="p5fs-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5fs-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g class="p5fs-duz" transform="translate(190 180)">
<g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="1 1;1 1;0.86 1.22;0.86 1.22;1 1"/><rect x="-30" y="-75" width="60" height="150" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0 0;0 0;0 -16.5;0 -16.5;0 0"/><line x1="0" y1="-83" x2="0" y2="-127" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0 0;0 0;0 16.5;0 16.5;0 0"/><line x1="0" y1="83" x2="0" y2="127" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
</g>
<g class="p5fs-dud" transform="translate(190 180)">
<g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="1 1;1 1;1.14 0.82;1.14 0.82;1 1"/><rect x="-30" y="-75" width="60" height="150" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0 0;0 0;0 13.5;0 13.5;0 0"/><line x1="0" y1="-127" x2="0" y2="-83" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0 0;0 0;0 -13.5;0 -13.5;0 0"/><line x1="0" y1="127" x2="0" y2="83" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
</g>
<g class="p5fs-spz" transform="translate(190 180)">
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.5;0.53;0.88;1" values="0 0;0 0;0 -3;0 -20;0 -20;0 0"/>
<polygon points="-30,-75 30,-75 30,0 24,5 18,0 12,5 6,0 0,5 -6,0 -12,5 -18,0 -24,5 -30,0" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="0" y1="-83" x2="0" y2="-127" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.5;0.53;0.88;1" values="0 0;0 0;0 3;0 20;0 20;0 0"/>
<polygon points="-30,75 30,75 30,0 24,5 18,0 12,5 6,0 0,5 -6,0 -12,5 -18,0 -24,5 -30,0" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="0" y1="83" x2="0" y2="127" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
</g>
<g class="p5fs-spd" transform="translate(190 180)">
<g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="1 1;1 1;1 0.97;1 0.97;1 1"/><rect x="-30" y="-75" width="60" height="150" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0 0;0 0;0 2.3;0 2.3;0 0"/><line x1="0" y1="-127" x2="0" y2="-83" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
<g><animateTransform attributeName="transform" type="translate" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0 0;0 0;0 -2.3;0 -2.3;0 0"/><line x1="0" y1="127" x2="0" y2="83" stroke="#E53009" stroke-width="4" marker-end="url(#p5fs-pr)"/></g>
</g>
<g class="p5fs-duz">
<rect x="430" y="92" width="320" height="126" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="450" y="120" font-size="15" fill="#7A858B">Maßgebende Spannung</text>
<text x="450" y="150" font-size="20" font-weight="700" fill="#022541">Vergleichsspannung (von Mises)</text>
<text x="450" y="176" font-size="15" font-family="Roboto Mono, monospace" fill="#009EE3">Equivalent (von-Mises)</text>
<text x="450" y="206" font-size="16" fill="#022541">gegen die Streckgrenze</text></g>
<g class="p5fs-dud">
<rect x="430" y="92" width="320" height="148" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="450" y="120" font-size="15" fill="#7A858B">Maßgebende Spannung</text>
<text x="450" y="150" font-size="20" font-weight="700" fill="#022541">Vergleichsspannung (von Mises)</text>
<text x="450" y="176" font-size="15" font-family="Roboto Mono, monospace" fill="#009EE3">Equivalent (von-Mises)</text>
<text x="450" y="206" font-size="16" fill="#022541">gegen die Streckgrenze,</text>
<text x="450" y="228" font-size="16" fill="#022541">Zug und Druck zählen gleich</text></g>
<g class="p5fs-spz">
<rect x="430" y="92" width="320" height="148" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="450" y="120" font-size="15" fill="#7A858B">Maßgebende Spannung</text>
<text x="450" y="150" font-size="20" font-weight="700" fill="#022541">größte Hauptspannung</text>
<text x="450" y="176" font-size="15" font-family="Roboto Mono, monospace" fill="#009EE3">Maximum Principal</text>
<text x="450" y="206" font-size="16" fill="#022541">gegen die Zugfestigkeit,</text>
<text x="450" y="228" font-size="16" fill="#022541">Grauguss: 240 MPa</text></g>
<g class="p5fs-spd">
<rect x="430" y="92" width="320" height="148" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="450" y="120" font-size="15" fill="#7A858B">Maßgebende Spannung</text>
<text x="450" y="150" font-size="20" font-weight="700" fill="#022541">größte Hauptspannung</text>
<text x="450" y="176" font-size="15" font-family="Roboto Mono, monospace" fill="#009EE3">Maximum Principal</text>
<text x="450" y="206" font-size="16" fill="#022541">hier negativ: kein Trennbruch.</text>
<text x="450" y="228" font-size="16" fill="#022541">Druckfestigkeit von Grauguss: 820 MPa</text></g>
<g class="p5fs-duz" fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0;0;1;1;0"/><text x="262" y="176" text-anchor="start">Fließen: Der Stab</text><text x="262" y="195" text-anchor="start">bleibt verformt</text><path d="M258,172 Q240,170 220,174" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5fs-pn)"/></g>
<g class="p5fs-dud" fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0;0;1;1;0"/><text x="268" y="176" text-anchor="start">Fließen: Der Stab</text><text x="268" y="195" text-anchor="start">bleibt verformt</text><path d="M264,172 Q246,170 228,174" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5fs-pn)"/></g>
<g class="p5fs-spz" fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0;0;1;1;0"/><text x="262" y="176" text-anchor="start">Trennbruch: Riss quer</text><text x="262" y="195" text-anchor="start">zur Zugrichtung</text><path d="M258,172 Q240,172 224,180" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5fs-pn)"/></g>
<g class="p5fs-spd" fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.2;0.55;0.88;1" values="0;0;1;1;0"/><text x="262" y="180" text-anchor="start">Der Stab hält</text><path d="M258,176 Q240,174 224,180" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5fs-pn)"/></g>
</g>
</svg>
<p class="sg-text">
<span class="p5fs-duz"><strong>Duktil, Zug:</strong> Der Werkstoff fließt und bleibt verformt.</span>
<span class="p5fs-dud"><strong>Duktil, Druck:</strong> Er fließt genauso. Die Vergleichsspannung kennt kein Vorzeichen.</span>
<span class="p5fs-spz"><strong>Spröde, Zug:</strong> <span style="color:#E53009">Ein Riss geht quer zur größten Zugspannung auf.</span></span>
<span class="p5fs-spd"><strong>Spröde, Druck:</strong> Derselbe Werkstoff hält auf Druck ein Mehrfaches aus.</span>
</p>
</div>
<!-- festigkeit-schalter:ende -->

$$
\sigma_v = \sqrt{\tfrac{1}{2}\left[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2\right]}
$$

- $\sigma_v$: Vergleichsspannung nach von Mises in MPa
- $\sigma_1, \sigma_2, \sigma_3$: Hauptspannungen in MPa, $\sigma_1$ ist die größte

- Von Mises kennt kein Vorzeichen: Druck und Zug zählen gleich.
- Die 1. Hauptspannung unterscheidet: Unter Druck ist sie klein oder negativ.

!!! tip "Erkenntnis"
    Wenn der Werkstoff duktil ist, dann werten Sie die Vergleichsspannung gegen die Streckgrenze aus. Wenn er spröde ist, dann die größte Hauptspannung gegen die Zugfestigkeit. Am Flanschrohr sehen Sie gleich, dass dieselben Spannungen für Stahl und für Grauguss verschieden zu bewerten sind.

## Aufgabenstellung

- [ ] Im Modell aus „Schraube vorgespannt“ (4 MPa) `Equivalent (von-Mises)` und `Maximum Principal` für die Halbschalen auswerten. Wo liegt jeweils das Maximum?
- [ ] Unter `Engineering Data` den Werkstoff `Gray Cast Iron` aus `General Materials` hinzufügen und den Halbschalen zuweisen. Die Schraube bleibt Stahl.
- [ ] Neu rechnen und beide Spannungen noch einmal auswerten.
- [ ] Für Grauguss die Sicherheit mit dem `Stress Tool` bestimmen.

`Gray Cast Iron` in der Bibliothek von ANSYS:

| Größe | Wert |
|---|---|
| Elastizitätsmodul | 110 GPa (Stahl: 200 GPa) |
| Querkontraktionszahl | 0,28 |
| Zugfestigkeit (`Tensile Ultimate Strength`) | 240 MPa |
| Druckfestigkeit (`Compressive Ultimate Strength`) | 820 MPa |
| Streckgrenze (`Tensile Yield Strength`) | 0, Grauguss hat keine |

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Sicherheit für spröden Werkstoff (Stress Tool)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Stress Tool einfügen</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Stress Tool → Max Tensile Stress</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Grenze wählen</p>
    <p><code>Detailfenster → Stress Limit Type: Tensile Ultimate Per Material</code>, dann <code>Safety Factor</code> auswerten. Voreingestellt ist <code>Tensile Yield Per Material</code>: Weil die Streckgrenze von Grauguss 0 ist, zeigt Mechanical damit überall die Sicherheit 0.</p>
  </div>

</div>

## Gesucht

### Wo liegt unter dem Schraubenkopf die größte Spannung, und welche Spannung zeigt sie groß?

<div class="multiple-choice-question" data-correct="A" data-points="5" data-attempts="2" data-hints="Unter dem Kopf wird der Flansch zusammengedrückt. Was macht die 1. Hauptspannung mit Druck?">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5f1_a" name="p5f1">
      <label for="p5f1_a">Von Mises zeigt dort einen hohen Wert, die 1. Hauptspannung einen kleinen: Es ist vor allem Druck.</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5f1_b" name="p5f1">
      <label for="p5f1_b">Beide zeigen dort denselben Wert.</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5f1_c" name="p5f1">
      <label for="p5f1_c">Die 1. Hauptspannung zeigt dort einen hohen Wert, von Mises einen kleinen.</label>
    </div>
  </div>
</div>

### Welche Auswertung passt zu einem Flansch aus Grauguss?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Wie versagt ein spröder Werkstoff?">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5f2_a" name="p5f2">
      <label for="p5f2_a">Vergleichsspannung nach von Mises gegen die Streckgrenze</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5f2_b" name="p5f2">
      <label for="p5f2_b">Größte Hauptspannung gegen die Zugfestigkeit</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5f2_c" name="p5f2">
      <label for="p5f2_c">Kleinste Hauptspannung gegen die Druckfestigkeit</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Was der Vergleich zeigt**

| Halbschalen aus Grauguss, 4 MPa | Vergleichsspannung | 1. Hauptspannung |
|---|---|---|
| Rohrinnenwand an der Fuge | 209 MPa | 205 MPa |
| Ring unter dem Kopf | 300 bis 650 MPa | −150 bis −300 MPa |
| Bohrungsrand an der Fuge | 978 MPa | 1014 MPa |

<figure style="text-align:center;">
  <img src="../images/Stufe5_Mises.png" alt="Vergleichsspannung um die Bohrung, Blick auf die Kopfauflage: der Ring unter dem Kopf ist hoch beansprucht" width="440">
  <img src="../images/Stufe5_Hauptspannung.png" alt="1. Hauptspannung an derselben Stelle: der Ring unter dem Kopf ist blau, also Druck, das Maximum liegt in der Bohrung an der Fuge" width="440">
  <figcaption>Dieselbe Stelle, links die Vergleichsspannung, rechts die 1. Hauptspannung</figcaption>
</figure>

- Die Spannungen sind fast dieselben wie mit Stahl (Rohrinnenwand 204 MPa). Geändert hat sich die Bewertung.
- Unter dem Kopf meldet von Mises hohe Werte. Die 1. Hauptspannung ist dort negativ: Es ist Druck, und davon hält Grauguss 820 MPa aus.
- An der Rohrinnenwand ist es Zug: 205 MPa gegen 240 MPa Zugfestigkeit, Sicherheit etwa 1,2. Für Stahl wäre dieselbe Stelle unkritisch.
- Am Bohrungsrand in der Fuge drücken die Flansche aufeinander und biegen sich. Dort liegt die Sicherheit bei 0,24: Ein Flansch aus Grauguss würde von der Bohrung aus reißen.
- Der weichere Flansch ändert auch die Schraubenkraft: 46 100 N statt 42 000 N mit Stahl.

<figure style="text-align:center;">
  <img src="../images/Stufe5_Sicherheit.png" alt="Sicherheit gegen Trennbruch für Grauguss: rot unter 1 rund um die Bohrung auf der Fugenseite, orange zwischen 1 und 5 an Flansch und Rohrinnenwand" width="640">
  <figcaption>Sicherheit nach <code>Max Tensile Stress</code> für Grauguss, Verformung 20-fach überhöht: Rot heißt unter 1</figcaption>
</figure>

</div>
