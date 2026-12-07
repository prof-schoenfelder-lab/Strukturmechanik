---
icon: material/rotate-3d-variant
hide:
  - toc
sektion: Gelenke
title: Gelenk, Kurbelarm mit Pedal
order: 160
kurz: Zwei Bauteile, die sich gegeneinander drehen können
thumb: images/Kachel_Gelenk.excalidraw.png
typ: uebung
---

# :material-rotate-3d-variant: Gelenk: Kurbelarm mit Pedal

<!-- ENTWURF: Werte aus ANSYS 2025 R2 (Journal, 04.12.), Spannung in der Pedalbohrung von Felix im Archiv abgelesen (07.12.). Die Klickwege für Joint und Moment Reaction sind nicht von Hand im Pool geprüft (Detailfenster des Gelenks belegt: Body-Body, Revolute, Scope je 1 Face). -->

Am Flanschrohr ging es um Flächen, die aufeinander drücken, und um die Schraube, die sie zusammenhält. Ein Pedal sitzt anders am Kurbelarm: Es überträgt die Trittkraft, kann sich aber um seine Achse drehen. Dafür gibt es das Gelenk (`Joint`). Die Grafik zeigt das Beispiel dieser Seite.

<!-- gelenk-schalter:start -->
<div class="sg p5gl">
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
.p5gl{max-width:780px}
#p5gl-g:checked~.sg-schalter label[for=p5gl-g] .sg-knopf{background:#009EE3}
#p5gl-g:checked~.sg-schalter label[for=p5gl-g] .sg-knopf::after{left:20px}
#p5gl-g:focus-visible~.sg-schalter label[for=p5gl-g]{outline:2px solid #009EE3}
#p5gl-h:checked~.sg-schalter label[for=p5gl-h] .sg-knopf{background:#009EE3}
#p5gl-h:checked~.sg-schalter label[for=p5gl-h] .sg-knopf::after{left:20px}
#p5gl-h:focus-visible~.sg-schalter label[for=p5gl-h]{outline:2px solid #009EE3}
#p5gl-g:not(:checked)~.sg-schalter .p5gl-h0{visibility:visible}
#p5gl-g:not(:checked)~.sg-schalter label[for=p5gl-g]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
#p5gl-g:checked~#p5gl-h:not(:checked)~.sg-schalter .p5gl-h1{visibility:visible}
#p5gl-g:checked~#p5gl-h:not(:checked)~.sg-schalter label[for=p5gl-h]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
.p5gl .p5gl-a{display:none}
#p5gl-g:not(:checked)~svg .p5gl-a,#p5gl-g:not(:checked)~.sg-text .p5gl-a{display:inline}
.p5gl .p5gl-b{display:none}
#p5gl-g:checked~#p5gl-h:not(:checked)~svg .p5gl-b,#p5gl-g:checked~#p5gl-h:not(:checked)~.sg-text .p5gl-b{display:inline}
.p5gl .p5gl-c{display:none}
#p5gl-g:checked~#p5gl-h:checked~svg .p5gl-c,#p5gl-g:checked~#p5gl-h:checked~.sg-text .p5gl-c{display:inline}
#p5gl-g:not(:checked)~.sg-schalter label[for=p5gl-h]{opacity:.4;pointer-events:none}
</style>
<input type="checkbox" id="p5gl-g">
<input type="checkbox" id="p5gl-h">
<div class="sg-schalter">
<label for="p5gl-g"><span class="sg-los l p5gl-h0">Zum Ausprobieren hier klicken<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span><span class="sg-knopf"></span>Drehgelenk (Joint)</label>
<label for="p5gl-h"><span class="sg-los r p5gl-h1"><svg viewBox="0 0 34 30" width="34" height="30" style="transform:scaleX(-1)"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg>Jetzt das Pedal halten</span><span class="sg-knopf"></span>Pedal gehalten (Remote Displacement)</label>
</div>
<svg class="sg-bild" viewBox="0 20 780 320" width="780" role="img" aria-label="Kurbelarm mit Pedal von der Seite, am Tretlager fest, 1000 N auf der vorderen Hälfte des Pedals. Mit Verbund kann sich das Pedal nicht drehen, die Kraft verdreht den Kurbelarm mit. Mit Drehgelenk ohne Halt dreht sich das Pedal weg. Mit Drehgelenk und gehaltenem Pedal bleibt das Pedal gerade, am Kurbelarm kommt nur die Trittkraft an.">
<defs><marker id="p5gl-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5gl-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g class="p5gl-a"><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 130 170;0 130 170;2.3 130 170;2.3 130 170;0 130 170"/>
<rect x="86" y="137" width="462" height="66" rx="4" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="130" cy="170" r="22" fill="#fff" stroke="#00964E" stroke-width="5"/>
<g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 504 170;0 504 170;0 504 170;0 504 170;0 504 170"/>
<rect x="405" y="148" width="198" height="44" rx="3" fill="#E3F3FB" fill-opacity="0.88" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="504" cy="170" r="15" fill="#004699" stroke="#00964E" stroke-width="5"/>
</g></g></g>
<g class="p5gl-b"><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 130 170;0 130 170;2 130 170;2 130 170;0 130 170"/>
<rect x="86" y="137" width="462" height="66" rx="4" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="130" cy="170" r="22" fill="#fff" stroke="#00964E" stroke-width="5"/>
<g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 504 170;0 504 170;68 504 170;68 504 170;0 504 170"/>
<rect x="405" y="148" width="198" height="44" rx="3" fill="#E3F3FB" fill-opacity="0.88" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="504" cy="170" r="15" fill="#004699" stroke="#009EE3" stroke-width="5"/>
</g></g></g>
<g class="p5gl-c"><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 130 170;0 130 170;2 130 170;2 130 170;0 130 170"/>
<rect x="86" y="137" width="462" height="66" rx="4" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="130" cy="170" r="22" fill="#fff" stroke="#00964E" stroke-width="5"/>
<g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 504 170;0 504 170;-2 504 170;-2 504 170;0 504 170"/>
<rect x="405" y="148" width="198" height="44" rx="3" fill="#E3F3FB" fill-opacity="0.88" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="504" cy="170" r="15" fill="#004699" stroke="#009EE3" stroke-width="5"/>
</g></g></g>
<line x1="554" y1="74" x2="554" y2="142" stroke="#E53009" stroke-width="4" marker-end="url(#p5gl-pr)"/>
<text x="554" y="66" text-anchor="middle" font-size="17" fill="#E53009">1000 N auf die vordere Hälfte</text>
<g fill="#7A858B" font-size="16" font-style="italic"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.35;0.92;1" values="1;1;0;0;1"/><text x="20" y="76" text-anchor="start">Tretlager: fest</text><text x="20" y="95" text-anchor="start">(Fixed Support)</text><path d="M60,100 Q74,128 110,152" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5gl-pn)"/></g>
<g class="p5gl-a" fill="#7A858B" font-size="16" font-style="italic"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.35;0.92;1" values="1;1;0;0;1"/><text x="300" y="268" text-anchor="start">Pedalachse im Kurbelarm:</text><text x="300" y="287" text-anchor="start">fest verbunden</text><path d="M420,258 Q470,250 492,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5gl-pn)"/></g>
<g class="p5gl-b" fill="#7A858B" font-size="16" font-style="italic"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.35;0.92;1" values="1;1;0;0;1"/><text x="280" y="262" text-anchor="start">Pedalachse im Kurbelarm:</text><text x="280" y="281" text-anchor="start">Drehgelenk, frei ist nur</text><text x="280" y="300" text-anchor="start">die Drehung um die Achse</text><path d="M410,252 Q466,246 492,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5gl-pn)"/></g>
<g class="p5gl-c" fill="#7A858B" font-size="16" font-style="italic"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.35;0.92;1" values="1;1;0;0;1"/><text x="280" y="262" text-anchor="start">Pedalachse im Kurbelarm:</text><text x="280" y="281" text-anchor="start">Drehgelenk, frei ist nur</text><text x="280" y="300" text-anchor="start">die Drehung um die Achse</text><path d="M410,252 Q466,246 492,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5gl-pn)"/></g>
<g class="p5gl-a" fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/><text x="110" y="262" text-anchor="start">Das Pedal kann sich nicht drehen:</text><text x="110" y="281" text-anchor="start">Die Kraft vorn verdreht</text><text x="110" y="300" text-anchor="start">den Kurbelarm mit</text><path d="M250,252 Q330,240 444,200" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5gl-pn)"/></g>
<g class="p5gl-a" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/><path d="M530,136 A46 46 0 0 1 534,214" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5gl-pr)"/></g>
<g class="p5gl-b" fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/><text x="250" y="274" text-anchor="start">Nichts hält das Pedal:</text><text x="250" y="293" text-anchor="start">Es dreht sich weg</text><path d="M392,268 Q450,262 484,240" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5gl-pn)"/></g>
<g class="p5gl-c" fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/><text x="130" y="262" text-anchor="start">Der Fuß hält das Pedal gerade,</text><text x="130" y="281" text-anchor="start">am Kurbelarm kommt</text><text x="130" y="300" text-anchor="start">nur die Trittkraft an</text><path d="M262,252 Q340,240 444,202" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5gl-pn)"/></g>
</g>
</svg>
<p class="sg-text">
<span class="p5gl-a"><strong>Bonded (Verbund):</strong> Pedal und Kurbelarm sind wie verklebt. Auch das Moment um die Pedalachse geht in den Kurbelarm, das kann ein echtes Pedal nicht.</span>
<span class="p5gl-b"><strong>Drehgelenk, Pedal frei:</strong> Das Gelenk überträgt die Kraft, aber kein Moment um die Achse. <span style="color:#E53009">Ohne Halt dreht sich das Pedal weg.</span></span>
<span class="p5gl-c"><strong>Drehgelenk, Pedal gehalten:</strong> Der Fuß hält das Pedal (<code>Remote Displacement</code>). Der Kurbelarm bekommt nur die Trittkraft.</span>
</p>
</div>
<!-- gelenk-schalter:ende -->

!!! tip "Erkenntnis"
    Wenn sich zwei Bauteile gegeneinander bewegen sollen, dann verbinden Sie sie mit einem Gelenk (`Joint`) und geben frei, welche Bewegung erlaubt ist. Ein Kontakt verbindet zwei Flächen, die sich berühren. Ein Gelenk verbindet zwei Bauteile über einen Punkt und sperrt oder erlaubt jeden der sechs Freiheitsgrade einzeln.

## Gegeben

[:material-paperclip: Kurbel_Pedal.step](assets/Kurbel_Pedal.step)

- Kurbelarm aus Stahl, 170 mm zwischen Tretlager und Pedalachse, Querschnitt 30 mm × 12 mm
- Pedal vereinfacht: Achse mit 14 mm Durchmesser und Trittkörper, ein Körper
- Lager: `Fixed Support` an der Tretlagerbohrung
- Last: 1000 N nach unten auf die Oberseite des Pedals
- Netzgröße 3 mm

## Handrechnung

Die Trittkraft greift 170 mm vor dem Tretlager an und biegt den Kurbelarm:

$$
M = F \cdot l
$$

- $M$: Biegemoment am Tretlager in Nm
- $F$: Trittkraft, 1000 N
- $l$: Kurbellänge, 170 mm

Das ergibt 170 Nm.

Sie rechnen das Pedal auf drei Wege. Gefragt ist jeweils ein Wert, die anderen stehen zur Kontrolle dabei.

## A: `Bonded` (Verbund)

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Kurbelarm mit Pedal: Bonded (Verbund) rechnen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Rechnen wie importiert</p>
    <p>Geometrie einlesen, Lager und Kraft setzen, rechnen. Mechanical hat zwischen Achse und Bohrung beim Import einen Kontakt mit <code>Bonded</code> (Verbund) angelegt.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">In der Pedalbohrung auswerten</p>
    <p><code>Equivalent Stress</code> einfügen, unter <code>Detailfenster → Geometry</code> die Bohrung im Kurbelarm am Pedal wählen (eine Fläche). <code>Total Deformation</code> einfügen, unter <code>Detailfenster → Geometry</code> den Kurbelarm wählen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Moment am Tretlager ablesen</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Probe → Moment Reaction</code>, <code>Boundary Condition: Fixed Support</code>. Das Biegemoment aus der Handrechnung ist der Anteil um z.</p>
  </div>

</div>

**Zur Kontrolle:** größte Verformung des Kurbelarms 0,430 mm, Moment um z am Tretlager 170,0 Nm wie in der Handrechnung.

### Die größte Vergleichsspannung in der Pedalbohrung in MPa mit `Bonded` (Verbund)

<div class="numeric-question" data-answer="299" data-tolerance="9" data-points="5" data-attempts="5" data-hints="Equivalent Stress nur auf der Bohrung im Kurbelarm am Pedal (Detailfenster → Geometry: die Bohrungsfläche), Netzgröße 3 mm. Das Maximum liegt am Rand der Bohrung.">
</div>

## B: Drehgelenk

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Drehgelenk zwischen zwei Körpern (Joint)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Drehgelenk einfügen</p>
    <p>Den Kontakt unterdrücken. <code>Rechtsklick Strukturbaum Connections → Insert → Joint</code>, <code>Detailfenster → Connection Type: Body-Body</code>, <code>Type: Revolute</code>. <code>Reference → Scope</code>: die Bohrung im Kurbelarm, <code>Mobile → Scope</code>: die Mantelfläche der Pedalachse. Im Grafikfenster zeigt Mechanical, welche Bewegung frei bleibt: nur die Drehung um die Achse (<code>RZ</code>).</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Pedal gegen Drehen halten</p>
    <p>Das Pedal kann sich jetzt frei um seine Achse drehen. Der Fuß hält es: <code>Remote Displacement</code> auf die Oberseite des Pedals, nur <code>Rotation Z: 0</code>, alles andere <code>Free</code>.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Neu rechnen</p>
    <p>Spannung, Verformung und Moment aus A bleiben im Strukturbaum und werden neu berechnet.</p>
  </div>

</div>

<figure style="text-align:center;">
  <img src="../images/Gelenk_Detailfenster.png" alt="Drehgelenk in Mechanical: Detailfenster mit Connection Type Body-Body und Type Revolute, im Grafikfenster die Bohrung im Kurbelarm und die Achse des Pedals markiert, frei ist nur die Drehung RZ" width="900">
  <figcaption>Das Drehgelenk in Mechanical: Bohrung (Reference) und Achse (Mobile), frei ist nur die Drehung um die Achse</figcaption>
</figure>

**Zur Kontrolle:** größte Verformung des Kurbelarms 0,427 mm, Moment um z am Tretlager 170,0 Nm.

### Die größte Vergleichsspannung in der Pedalbohrung in MPa mit Drehgelenk

<div class="numeric-question" data-answer="140" data-tolerance="4" data-points="5" data-attempts="5" data-hints="Kontakt unterdrückt, Joint Revolute zwischen Bohrung (Reference) und Achse (Mobile), Remote Displacement auf der Pedaloberseite mit nur Rotation Z: 0. Equivalent Stress nur auf der Bohrung im Kurbelarm am Pedal: Auf dem ganzen Kurbelarm springt das Maximum an die Tretlagerbohrung.">
</div>

## C: Pedal weglassen, `Remote Force`

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Pedal durch Remote Force ersetzen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Pedal unterdrücken</p>
    <p>Das Pedal unterdrücken und alles, was an ihm hängt: Kraft, Gelenk und <code>Remote Displacement</code>.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kraft als Remote Force</p>
    <p><code>Remote Force</code> auf die Bohrung im Kurbelarm, 1000 N nach unten, Angriffspunkt in der Mitte der Pedaloberseite (x = 170 mm, y = 10 mm, z = 67 mm). Dann rechnen.</p>
  </div>

</div>

`Remote Displacement` und `Remote Force` kennen Sie aus [Praktikum 2](../../P2_Geometrie_Randbedingungen/02_Lagerungen/RemoteDisplacement.md).

**Zur Kontrolle:** größte Vergleichsspannung in der Pedalbohrung 129 MPa, Moment um z am Tretlager 170,0 Nm.

### Die größte Verformung des Kurbelarms in mm mit `Remote Force`

<div class="numeric-question" data-answer="0.438" data-tolerance="0.01" data-points="5" data-attempts="5" data-hints="Total Deformation nur auf dem Kurbelarm. Das Pedal ist unterdrückt, die Kraft sitzt als Remote Force auf der Bohrung, Angriffspunkt x = 170 mm, y = 10 mm, z = 67 mm.">
</div>

## Zusatz: Kraft vorn am Pedal

Die Kraft nur auf die vordere Hälfte der Pedaloberseite setzen und Weg A und B noch einmal rechnen: Was ändert sich am Moment am Tretlager?

<div class="solution-images" markdown="1">

**Was das Beispiel zeigt**

| Weg | größte Vergleichsspannung in der Pedalbohrung | größte Verformung des Kurbelarms | Moment um z am Tretlager |
|---|---|---|---|
| A: `Bonded` (Verbund) | 299 MPa | 0,430 mm | 170,0 Nm |
| B: Drehgelenk | 140 MPa | 0,427 mm | 170,0 Nm |
| C: `Remote Force` ohne Pedal | 129 MPa | 0,438 mm | 170,0 Nm |

<figure style="text-align:center;">
  <img src="../images/Gelenk_Vergleich.png" alt="Balkendiagramm: Vergleichsspannung in der Pedalbohrung mit Bonded 299 MPa, mit Drehgelenk 140 MPa, mit Remote Force 129 MPa; Moment am Tretlager bei mittiger Kraft immer 170 Nm, bei Kraft vorn mit Verbund 192,5 Nm, mit Drehgelenk 170 Nm" width="900">
</figure>

- Bei mittiger Kraft liefern alle drei Wege das Moment aus der Handrechnung, 170 Nm.
- Mit `Bonded` (Verbund) ist die Spannung in der Pedalbohrung gut doppelt so hoch wie mit Drehgelenk: 299 statt 140 MPa.
- Drehgelenk und `Remote Force` liegen nah beieinander, aber nicht gleich: 140 und 129 MPa. Das Gelenk koppelt die Bohrung starr (`Behavior: Rigid`), die `Remote Force` verformbar (`Behavior: Deformable`), beides Voreinstellung.
- Wenn das Pedal selbst nicht interessiert, dann kann es mit der `Remote Force` wegbleiben. In der Bohrung liegt die Spannung dann 8 % unter dem Drehgelenk.

<figure style="text-align:center;">
  <img src="../images/Gelenk_A_Verbund.png" alt="Vergleichsspannung im Kurbelarm mit Bonded: Maximum 299 MPa am Rand der Pedalbohrung" width="440">
  <img src="../images/Gelenk_B_Drehgelenk.png" alt="Vergleichsspannung auf dem ganzen Kurbelarm mit Drehgelenk: Maximum 167 MPa am Rand der Tretlagerbohrung" width="440">
  <figcaption>Ausgewertet auf dem ganzen Kurbelarm: links <code>Bonded</code> (Maximum 299 MPa am Rand der Pedalbohrung), rechts Drehgelenk von der anderen Seite (Maximum 167 MPa am Rand der Tretlagerbohrung). Die Legenden sind verschieden.</figcaption>
</figure>

- Wenn die Spannung auf dem ganzen Kurbelarm ausgewertet wird, dann springt das Maximum mit Drehgelenk und mit `Remote Force` an den Rand der Tretlagerbohrung (167 MPa). Dort endet der `Fixed Support`: eine Singularität, der Wert sagt nichts über die Verbindung ([Ergebnisse prüfen](../03_Auswertung/Pruefen.md)). Deshalb wird hier in der Pedalbohrung ausgewertet.

| Kraft vorn | Moment um z am Tretlager |
|---|---|
| A: `Bonded` (Verbund) | 192,5 Nm |
| B: Drehgelenk | 170,0 Nm |

- Kraft vorn: Mit `Bonded` (Verbund) wandert das Moment um die Pedalachse in den Kurbelarm, am Tretlager stehen 192,5 Nm. Ein echtes Pedal kann das nicht übertragen. Mit Drehgelenk bleiben es 170 Nm, die fehlenden 22,5 Nm trägt der Halt am Pedal (`Moment Reaction` am `Remote Displacement`).
- Wenn der Halt fehlt, dann rechnet Mechanical trotzdem und meldet dazu nichts. Verformung und Moment im Kurbelarm bleiben gleich, die Verformung des Pedals ist aber eine andere (4,3 mm statt 1,3 mm) und nicht belastbar.

</div>
