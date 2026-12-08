---
icon: material/arrow-expand-vertical
hide:
  - toc
sektion: Kontakte
title: Nichtlinearer Kontakt
order: 90
kurz: "Die Trennfuge darf aufgehen: Jetzt trägt die Schraube"
thumb: images/Kachel_Nichtlinear.excalidraw.png
typ: uebung
---

# :material-arrow-expand-vertical: Nichtlinearer Kontakt

Dasselbe Flanschrohr, jetzt darf die Trennfuge aufgehen.

## Fuge mit Reibung: Trennfuge lösen

<!-- rechnung-reibung:start -->
<style>
.p5rb{max-width:600px;margin:1em auto;text-align:center}
.p5rb svg{max-width:100%;height:auto}
.p5rb-marken{display:flex;gap:.8em;justify-content:center;flex-wrap:wrap;margin-bottom:.2em}
.p5rb-marken span{padding:.25em .7em;border:1px solid #E2E8EC;border-radius:6px;background:#F2F6F9;color:#022541;font-weight:600}
.p5rb-marken b{color:#009EE3}
.p5rb-marken .aus b{color:#7A858B}
</style>
<div class="p5rb">
<div class="p5rb-marken">
<span class="aus">Share Topology: <b>aus</b></span>
<span class="">Kontakt in der Trennfuge: <b>Frictional (Reibung)</b></span>
</div>
<svg viewBox="0 0 780 340" width="600" role="img" aria-label="Flansch mit Schraube unter Zug, zwei getrennte Netze mit Kontakt, die Fuge geht an der Rohrwand auf, außen drücken die Flansche aufeinander">
<defs><marker id="p5stpf" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker>
<marker id="p5sthw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g class="p5st-c"><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;-2.4 560 170;-2.4 560 170;0 560 170"/>
<polygon points="150,170 560,170 560,214 186,214 186,284 150,284" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="218.3" y1="170" x2="218.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="286.7" y1="170" x2="286.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="423.3" y1="170" x2="423.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="491.7" y1="170" x2="491.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="192" x2="560" y2="192" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="237" x2="186" y2="237" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="260" x2="186" y2="260" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="214" x2="186" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="218.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="286.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="423.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="491.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<line x1="168" y1="290" x2="168" y2="324" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="316" fill="#E53009" font-size="17">Zug</text></g>
<g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;2.4 560 170;2.4 560 170;0 560 170"/>
<polygon points="150,170 560,170 560,126 186,126 186,56 150,56" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<line x1="201.2" y1="170" x2="201.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="252.5" y1="170" x2="252.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="303.8" y1="170" x2="303.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="406.2" y1="170" x2="406.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="457.5" y1="170" x2="457.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="508.8" y1="170" x2="508.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="148" x2="560" y2="148" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="102" x2="186" y2="102" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="79" x2="186" y2="79" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="126" x2="186" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="201.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="252.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="303.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="406.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="457.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="508.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<line x1="168" y1="50" x2="168" y2="16" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="36" fill="#E53009" font-size="17">Zug</text></g>
<line x1="514" y1="170" x2="560" y2="170" stroke="#009EE3" stroke-width="6" stroke-linecap="round" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/></line>
<polygon points="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0" fill="#004699"><animate attributeName="points" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0;434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0;436.0,120.8 447.9,121.3 447.9,218.7 436.0,219.2;436.0,120.8 447.9,121.3 447.9,218.7 436.0,219.2;434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0"/></polygon><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;-2.4 560 170;-2.4 560 170;0 560 170"/><rect x="420" y="214" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="214" x2="431" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="214" x2="449" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="214" x2="459" y2="214" stroke="#00964E" stroke-width="5" stroke-linecap="round"/></g><g><animateTransform attributeName="transform" type="rotate" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0 560 170;0 560 170;2.4 560 170;2.4 560 170;0 560 170"/><rect x="420" y="112" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="112" x2="431" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="112" x2="449" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="126" x2="459" y2="126" stroke="#00964E" stroke-width="5" stroke-linecap="round"/></g><g fill="#7A858B" font-size="16" font-style="italic" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="0;0;1;1;0"/><text x="604" y="110">Keine Durchdringung:</text><text x="604" y="129">Die Flansche drücken</text><text x="604" y="148">aufeinander</text><path d="M612,155 Q606,170 568,171" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/></g></g><g fill="#7A858B" font-size="16" font-style="italic"><text x="250" y="22">Hier zur Darstellung verschieden vernetzt.</text><text x="250" y="41">Ohne Share Topology kann das Netz auch</text><text x="250" y="60">gleich sein (symmetrische Bauteile wie hier).</text><text x="250" y="79">Die Knoten gehören trotzdem nicht zusammen.</text><path d="M366,88 Q384,120 378,164" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/></g>
</g>
</svg>
</div>
<!-- rechnung-reibung:ende -->

Was passiert, wenn die Fuge aufgehen darf? Verklebt kamen an der Schraube 19 N an, die Betriebskraft je Schraube ist 18 400 N (Handrechnung).

Die Handrechnung nimmt an, dass die Kraft genau in der Schraubenachse ankommt. Im Flansch sitzt die Schraube neben der Rohrwand. Was das ausmacht, zeigt die FE-Rechnung.

Von den drei Kontakten ändern Sie nur die Trennfuge:

<figure style="text-align:center;">
<svg viewBox="0 0 780 240" width="780" style="max-width:100%;height:auto" role="img" aria-label="Schnitt durch die Flansche mit Schraube: drei Kontakte. Geändert wird nur der Kontakt in der Trennfuge zwischen Schale_oben und Schale_unten, die Kontakte an Kopf und Mutter bleiben Bonded">
<defs><marker id="p5kw-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<rect x="40" y="80" width="270" height="40" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="40" y="120" width="270" height="40" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<text x="50" y="105" font-size="14">Schale_oben</text><text x="50" y="145" font-size="14">Schale_unten</text>
<rect x="190" y="80" width="20" height="80" fill="#004699"/>
<rect x="172" y="60" width="56" height="20" rx="2" fill="#004699"/><rect x="172" y="160" width="56" height="20" rx="2" fill="#004699"/>
<text x="200" y="52" text-anchor="middle" font-size="14" fill="#004699">Schraube</text>
<line x1="174" y1="80" x2="226" y2="80" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<line x1="174" y1="160" x2="226" y2="160" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<line x1="42" y1="120" x2="188" y2="120" stroke="#009EE3" stroke-width="6" stroke-linecap="round"/>
<line x1="212" y1="120" x2="308" y2="120" stroke="#009EE3" stroke-width="6" stroke-linecap="round"/>
<path d="M352,74 Q300,60 234,78" fill="none" stroke="#7A858B" stroke-width="1.5" marker-end="url(#p5kw-g)"/>
<path d="M352,124 Q335,120 316,120" fill="none" stroke="#7A858B" stroke-width="1.5" marker-end="url(#p5kw-g)"/>
<path d="M352,194 Q300,196 234,164" fill="none" stroke="#7A858B" stroke-width="1.5" marker-end="url(#p5kw-g)"/>
<text x="360" y="62" fill="#00964E" font-weight="600">Kopf: bleibt Bonded (Verbund)</text>
<text x="360" y="82" font-size="14">Bonded - SYS\Schale_oben To SYS\Schraube</text>
<text x="360" y="118" fill="#009EE3" font-weight="700">Trennfuge: diesen Kontakt ändern</text>
<text x="360" y="138" font-size="14">Bonded - SYS\Schale_oben To SYS\Schale_unten</text>
<text x="360" y="184" fill="#00964E" font-weight="600">Mutter: bleibt Bonded (Verbund)</text>
<text x="360" y="204" font-size="14">Bonded - SYS\Schale_unten To SYS\Schraube</text>
</g>
</svg>
</figure>

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Trennfuge auf Reibung stellen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kontaktart ändern</p>
    <p>Unter <code>Strukturbaum → Connections → Contacts</code> den Kontakt der Trennfuge auswählen (<code>Bonded - SYS\Schale_oben To SYS\Schale_unten</code>), <code>Detailfenster → Type: Frictional</code>, <code>Friction Coefficient: 0,12</code>. Kopf und Mutter bleiben verklebt.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Vier Kerne einstellen</p>
    <p><code>Reiter Home → Solve → Cores: 4</code>. Nicht mehr, sonst reichen die Lizenzen im Pool nicht für alle.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Rechnen</p>
    <p><code>Reiter Home → Solve</code>. Im Pool dauert die Rechnung mit zwei Lastschritten auf vier Kernen etwa zweieinhalb Minuten, ein Mehrfaches der linearen.</p>
  </div>

</div>

### Warum dauert diese Rechnung länger?

- **Linear:** Die Steifigkeit aller Elemente steht in einer großen Tabelle, der Steifigkeitsmatrix. Sie hängt nur von Geometrie, Werkstoff und Lagerung ab und ist vor dem Rechnen bekannt. Mechanical löst das Gleichungssystem einmal.
- **Nichtlinear:** Die Steifigkeitsmatrix hängt vom Zustand ab, hier davon, wo die Fuge trägt. Diesen Zustand kennt Mechanical vorher nicht. Es stellt die Matrix für den Zustand auf, der gerade vorliegt, löst und prüft, ob die Kräfte damit im Gleichgewicht sind. Wenn nicht, folgt der nächste Durchlauf mit dem neuen Zustand.

<!-- nl-durchlauf:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 500" width="860" style="max-width:100%;height:auto" role="img" aria-label="Oben linear: Die Steifigkeit steht fest, die Gleichung wird einmal gelöst. Unten nichtlinear, Fuge mit Reibung: Durchlauf 1 nimmt die Fuge überall zu an, das Ergebnis verlangt innen Zug in der Fuge, das kann sie nicht. Durchlauf 2 nimmt die Fuge innen offen an, die Kräfte passen noch nicht. Im letzten Durchlauf trägt die Fuge nur außen und die Kräfte sind im Gleichgewicht.">
<defs><marker id="p5du-p7A858B" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5du-pE53009" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker><marker id="p5du-p022541" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#022541"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<text x="20.0" y="34.0" text-anchor="start" font-size="19" font-weight="700" fill="#022541">Linear</text>
<text x="20.0" y="56.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">1 Durchlauf</text>
<rect x="170" y="16" width="230" height="54" rx="5" fill="#F2F6F9" stroke="#E2E8EC" stroke-width="1.5"/>
<text x="285.0" y="49.0" text-anchor="middle" font-size="16" font-weight="700" fill="#022541">Steifigkeitsmatrix ist bekannt</text>
<path d="M404.0,43.0 L446.0,43.0" fill="none" stroke="#022541" stroke-width="2.5" marker-end="url(#p5du-p022541)"/>
<rect x="450" y="16" width="190" height="54" rx="5" fill="#E5F5FC" stroke="#009EE3" stroke-width="1.5"/>
<text x="545.0" y="49.0" text-anchor="middle" font-size="16" font-weight="700" fill="#022541">Gleichung lösen</text>
<path d="M644.0,43.0 L686.0,43.0" fill="none" stroke="#022541" stroke-width="2.5" marker-end="url(#p5du-p022541)"/>
<polyline points="703,44 710,52 723,35" fill="none" stroke="#00964E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<text x="732.0" y="50.0" text-anchor="start" font-size="18" font-weight="700" fill="#00964E">fertig</text>
<line x1="20" y1="92" x2="840" y2="92" stroke="#E2E8EC" stroke-width="1.5"/>
<text x="20.0" y="126.0" text-anchor="start" font-size="19" font-weight="700" fill="#022541">Nichtlinear: Fuge mit Reibung</text>
<text x="840.0" y="126.0" text-anchor="end" font-size="16" font-style="italic" fill="#7A858B">Die Steifigkeitsmatrix hängt vom Zustand der Fuge ab</text>
<rect x="20" y="146" width="250" height="300" rx="6" fill="#fff" stroke="#E2E8EC" stroke-width="1.5"/>
<text x="145.0" y="172.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">Durchlauf 1</text>
<text x="145.0" y="198.0" text-anchor="middle" font-size="16" fill="#2E3639">Zustand: Fuge überall zu</text>
<polygon points="55,298 235,298 235,268 81,268 81,232 55,232" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="55,298 235,298 235,328 81,328 81,364 55,364" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<rect x="160" y="258" width="10" height="80" fill="#022541"/>
<rect x="150" y="256" width="30" height="10" rx="2" fill="#022541"/><rect x="150" y="330" width="30" height="10" rx="2" fill="#022541"/>
<line x1="55" y1="298" x2="233" y2="298" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<path d="M69.0,295.0 L69.0,276.0" fill="none" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5du-pE53009)"/>
<path d="M69.0,301.0 L69.0,320.0" fill="none" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5du-pE53009)"/>
<path d="M99.0,295.0 L99.0,276.0" fill="none" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5du-pE53009)"/>
<path d="M99.0,301.0 L99.0,320.0" fill="none" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5du-pE53009)"/>
<text x="89.0" y="362.0" text-anchor="start" font-size="15" font-style="italic" fill="#7A858B">innen</text>
<text x="239.0" y="348.0" text-anchor="end" font-size="15" font-style="italic" fill="#7A858B">außen</text>
<line x1="36" y1="378" x2="254" y2="378" stroke="#E2E8EC"/>
<path d="M44,402 L60,418 M44,418 L60,402" stroke="#E53009" stroke-width="4" stroke-linecap="round"/>
<text x="74.0" y="405.0" text-anchor="start" font-size="16" font-weight="700" fill="#E53009">Die Fuge müsste innen</text>
<text x="74.0" y="425.0" text-anchor="start" font-size="16" font-weight="700" fill="#E53009">Zug übertragen</text>
<path d="M275.0,296.0 L300.0,296.0" fill="none" stroke="#022541" stroke-width="2.5" marker-end="url(#p5du-p022541)"/>
<rect x="305" y="146" width="250" height="300" rx="6" fill="#fff" stroke="#E2E8EC" stroke-width="1.5"/>
<text x="430.0" y="172.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">Durchlauf 2</text>
<text x="430.0" y="198.0" text-anchor="middle" font-size="16" fill="#2E3639">Zustand: Fuge innen offen</text>
<polygon points="340,290 520,298 520,268 366,261 366,224 340,224" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="340,298 520,298 520,328 366,328 366,364 340,364" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<rect x="445" y="258" width="10" height="80" fill="#022541"/>
<rect x="435" y="252" width="30" height="10" rx="2" fill="#022541"/><rect x="435" y="330" width="30" height="10" rx="2" fill="#022541"/>
<line x1="410" y1="298" x2="518" y2="298" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<text x="374.0" y="362.0" text-anchor="start" font-size="15" font-style="italic" fill="#7A858B">innen</text>
<text x="524.0" y="348.0" text-anchor="end" font-size="15" font-style="italic" fill="#7A858B">außen</text>
<line x1="321" y1="378" x2="539" y2="378" stroke="#E2E8EC"/>
<path d="M329,402 L345,418 M329,418 L345,402" stroke="#E53009" stroke-width="4" stroke-linecap="round"/>
<text x="359.0" y="405.0" text-anchor="start" font-size="16" font-weight="700" fill="#E53009">Die Kräfte passen</text>
<text x="359.0" y="425.0" text-anchor="start" font-size="16" font-weight="700" fill="#E53009">noch nicht</text>
<path d="M560.0,296.0 L585.0,296.0" fill="none" stroke="#022541" stroke-width="2.5" marker-end="url(#p5du-p022541)"/>
<rect x="590" y="146" width="250" height="300" rx="6" fill="#fff" stroke="#00964E" stroke-width="1.5"/>
<text x="715.0" y="172.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">letzter Durchlauf</text>
<text x="715.0" y="198.0" text-anchor="middle" font-size="16" fill="#2E3639">Zustand: Fuge trägt nur außen</text>
<polygon points="625,278 805,298 805,268 651,251 651,212 625,212" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="625,298 805,298 805,328 651,328 651,364 625,364" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<rect x="730" y="258" width="10" height="80" fill="#022541"/>
<rect x="720" y="248" width="30" height="10" rx="2" fill="#022541"/><rect x="720" y="330" width="30" height="10" rx="2" fill="#022541"/>
<line x1="769" y1="298" x2="803" y2="298" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<text x="659.0" y="362.0" text-anchor="start" font-size="15" font-style="italic" fill="#7A858B">innen</text>
<text x="809.0" y="348.0" text-anchor="end" font-size="15" font-style="italic" fill="#7A858B">außen</text>
<line x1="606" y1="378" x2="824" y2="378" stroke="#E2E8EC"/>
<polyline points="613,410 620,418 633,401" fill="none" stroke="#00964E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<text x="644.0" y="405.0" text-anchor="start" font-size="16" font-weight="700" fill="#00964E">Die Kräfte sind</text>
<text x="644.0" y="425.0" text-anchor="start" font-size="16" font-weight="700" fill="#00964E">im Gleichgewicht</text>
<text x="572.0" y="286.0" text-anchor="middle" font-size="22" font-weight="700" fill="#022541">…</text>
<text x="430.0" y="480.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">Jeder Durchlauf: Steifigkeitsmatrix für diesen Zustand aufstellen, lösen, prüfen</text>
</g>
</svg>
</figure>
<!-- nl-durchlauf:ende -->

- Jeder Durchlauf (Iteration) kostet etwa so viel wie eine ganze lineare Rechnung.
- Wie viele es waren, zeigt nach dem Rechnen `Strukturbaum → Solution Information`, `Detailfenster → Solution Output: Force Convergence`: ein Punkt je Durchlauf.

### Lastschritt, Teilschritt, Durchlauf

Mechanical bringt die Last dabei nicht auf einmal auf, sondern in Teilschritten. In jedem Teilschritt laufen die Durchläufe von oben ab.

Lastschritte (`Steps`) kennen Sie von oben: Die legen Sie an. Teilschritte (`Substeps`) sind neu: Die bildet Mechanical innerhalb eines Lastschritts.

<!-- lastschritte-schalter:start -->
<div class="sg p5ls">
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
.p5ls{max-width:780px}
#p5ls-t:checked~.sg-schalter label[for=p5ls-t] .sg-knopf{background:#009EE3}
#p5ls-t:checked~.sg-schalter label[for=p5ls-t] .sg-knopf::after{left:20px}
#p5ls-t:focus-visible~.sg-schalter label[for=p5ls-t]{outline:2px solid #009EE3}
#p5ls-t:not(:checked)~.sg-schalter .p5ls-h0{visibility:visible}
#p5ls-t:not(:checked)~.sg-schalter label[for=p5ls-t]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
.p5ls .p5ls-an{display:none}
#p5ls-t:checked~svg .p5ls-an,#p5ls-t:checked~.sg-text .p5ls-an{display:inline}
.p5ls .p5ls-aus{display:none}
#p5ls-t:not(:checked)~svg .p5ls-aus,#p5ls-t:not(:checked)~.sg-text .p5ls-aus{display:inline}
</style>
<input type="checkbox" id="p5ls-t">
<div class="sg-schalter">
<label for="p5ls-t"><span class="sg-los l p5ls-h0">Zum Ausprobieren hier klicken<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span><span class="sg-knopf"></span>Teilschritte (Substeps)</label>
</div>
<svg class="sg-bild" viewBox="0 0 800 290" width="780" role="img" aria-label="Druck über der Zeit mit zwei Lastschritten: Am Ende von Lastschritt 1 gelten 4 MPa, am Ende von Lastschritt 2 gelten 8 MPa. Mit Teilschritten zerlegt Mechanical jeden Lastschritt in vier Teile und rechnet nach jedem Teil.">
<defs><marker id="p5ls-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5ls-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<rect x="90" y="34" width="235" height="206" fill="#F2F6F9"/>
<text x="207" y="54" text-anchor="middle" font-size="17" font-weight="700" fill="#022541">Lastschritt 1</text>
<rect x="325" y="34" width="235" height="206" fill="#E3F3FB"/>
<text x="442" y="54" text-anchor="middle" font-size="17" font-weight="700" fill="#022541">Lastschritt 2</text>
<path d="M90,30 V240 H580" fill="none" stroke="#2E3639" stroke-width="1.5"/>
<text x="90" y="260" text-anchor="middle" font-size="15" fill="#2E3639">0</text>
<text x="325" y="260" text-anchor="middle" font-size="15" fill="#2E3639">1</text>
<text x="560" y="260" text-anchor="middle" font-size="15" fill="#2E3639">2</text>
<line x1="90" y1="150.0" x2="560" y2="150.0" stroke="#E2E8EC"/>
<text x="82" y="155.0" text-anchor="end" font-size="15" fill="#2E3639">4</text>
<line x1="90" y1="60.0" x2="560" y2="60.0" stroke="#E2E8EC"/>
<text x="82" y="65.0" text-anchor="end" font-size="15" fill="#2E3639">8</text>
<text x="325" y="282" text-anchor="middle" font-size="15" font-weight="600" fill="#022541">Zeit (zählt nur die Schritte)</text>
<text x="30" y="137" text-anchor="middle" font-size="15" font-weight="600" fill="#022541" transform="rotate(-90 30 137)">Druck in MPa</text>
<path d="M90,240 L325,150.0 L560,60.0" fill="none" stroke="#009EE3" stroke-width="2.5"/>
<g class="p5ls-an">
<line x1="148.8" y1="240" x2="148.8" y2="217.5" stroke="#7A858B" stroke-dasharray="3 4"/>
<circle cx="148.8" cy="217.5" r="5" fill="#fff" stroke="#009EE3" stroke-width="2"/>
<line x1="207.5" y1="240" x2="207.5" y2="195.0" stroke="#7A858B" stroke-dasharray="3 4"/>
<circle cx="207.5" cy="195.0" r="5" fill="#fff" stroke="#009EE3" stroke-width="2"/>
<line x1="266.2" y1="240" x2="266.2" y2="172.5" stroke="#7A858B" stroke-dasharray="3 4"/>
<circle cx="266.2" cy="172.5" r="5" fill="#fff" stroke="#009EE3" stroke-width="2"/>
<line x1="383.8" y1="240" x2="383.8" y2="127.5" stroke="#7A858B" stroke-dasharray="3 4"/>
<circle cx="383.8" cy="127.5" r="5" fill="#fff" stroke="#009EE3" stroke-width="2"/>
<line x1="442.5" y1="240" x2="442.5" y2="105.0" stroke="#7A858B" stroke-dasharray="3 4"/>
<circle cx="442.5" cy="105.0" r="5" fill="#fff" stroke="#009EE3" stroke-width="2"/>
<line x1="501.2" y1="240" x2="501.2" y2="82.5" stroke="#7A858B" stroke-dasharray="3 4"/>
<circle cx="501.2" cy="82.5" r="5" fill="#fff" stroke="#009EE3" stroke-width="2"/>
</g>
<line x1="325" y1="240" x2="325" y2="150.0" stroke="#009EE3" stroke-dasharray="3 4"/>
<circle cx="325" cy="150.0" r="7" fill="#009EE3"/>
<line x1="560" y1="240" x2="560" y2="60.0" stroke="#009EE3" stroke-dasharray="3 4"/>
<circle cx="560" cy="60.0" r="7" fill="#009EE3"/>
<g fill="#7A858B" font-size="16" font-style="italic"><text x="585" y="150" text-anchor="start">Lastschritt (Step):</text><text x="585" y="169" text-anchor="start">Sie legen fest, welche Last</text><text x="585" y="188" text-anchor="start">an seinem Ende gilt</text><path d="M582,150 Q572,132 570,64.0" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5ls-pn)"/></g>
<g class="p5ls-aus" fill="#7A858B" font-size="16" font-style="italic"><text x="585" y="232" text-anchor="start">Ein Ergebnis je Lastschritt:</text><text x="585" y="251" text-anchor="start">für eine lineare Rechnung genug</text><path d="M582,226 Q470,200 335,154.0" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5ls-pn)"/></g>
<g class="p5ls-an" fill="#7A858B" font-size="16" font-style="italic"><text x="585" y="222" text-anchor="start">Teilschritt (Substep):</text><text x="585" y="241" text-anchor="start">Mechanical bringt die Last</text><text x="585" y="260" text-anchor="start">in Teilen auf und rechnet</text><text x="585" y="279" text-anchor="start">nach jedem Teil</text><path d="M582,232 Q520,236 450.5,110.0" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5ls-pn)"/></g>
</g>
</svg>
<p class="sg-text">
<span class="p5ls-aus"><strong>Nur Lastschritte:</strong> Mechanical rechnet einmal je Lastschritt. Wenn die Rechnung linear ist, dann genügt das.</span>
<span class="p5ls-an"><strong>Mit Teilschritten:</strong> Wenn die Rechnung nichtlinear ist, dann bringt Mechanical die Last in Teilen auf, damit es das Gleichgewicht sicher findet. Jeder Teilschritt liefert ein eigenes Ergebnis.</span>
</p>
</div>
<!-- lastschritte-schalter:ende -->

- Die Zahl der Teilschritte wählt Mechanical selbst (`Analysis Settings → Auto Time Stepping: Program Controlled`). Sie lässt sich dort auch vorgeben.
- Im Fenster `Tabular Data` steht nach dem Lösen eine Zeile je Teilschritt, zum Beispiel bei Zeit 0,2, 0,4, 0,7 und 1.

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Schraubenkraft ablesen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schraubenkraft ablesen</p>
    <p>Die <code>Force Reaction</code> an der Schraube haben Sie schon angelegt. Nach dem Rechnen zeigt sie den neuen Wert, wieder der Anteil quer zur Fuge (y).</p>
  </div>

</div>

<div class="wd-reihe" markdown="1">
<div class="wd-links" markdown="1">

### Die Schraubenkraft in N bei einem Druck von 4 MPa

<div class="numeric-question" data-diagramm="p5nl" data-diagramm-x="4" data-answer="37273" data-tolerance="1500" data-points="5" data-attempts="5" data-hints="Nur die Trennfuge steht auf Frictional mit 0,12, Kopf und Mutter bleiben Bonded. Abgelesen wird der Betrag des Anteils in y an der Force Reaction des Kontakts Kopf an Flansch bei Zeit 1 (4 MPa).">
</div>

### Der Test: die Schraubenkraft in N bei 8 MPa (Zeit 2)

Derselbe Test wie bei „Ein Stück“: Die Last ist doppelt so groß. Schätzen Sie erst, dann lesen Sie ab.

<div class="numeric-question" data-diagramm="p5nl" data-diagramm-x="8" data-answer="74547" data-tolerance="3000" data-points="5" data-attempts="5" data-hints="Dieselbe Force Reaction am Kontakt Kopf an Flansch, im Fenster Tabular Data die Zeile für Zeit 2, Anteil in y als Betrag.">
</div>

</div>
<div class="wertediagramm" data-diagramm="p5nl" data-x-titel="Innendruck in MPa" data-y-titel="Schraubenkraft in N" data-x-max="10" data-y-max="100000" data-frage="Wo landet der Punkt|bei 8 MPa?" data-erkenntnis="Wieder eine Gerade|durch den Ursprung"></div>
</div>

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Spannung an der Rohrinnenwand auswerten">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spannung nur an der Rohrinnenwand auswerten</p>
    <p>Eine zweite <code>Equivalent Stress</code> anlegen und auf die Rohrinnenwand beschränken: <code>Detailfenster → Scoping Method: Named Selection</code>, <code>Named Selection: P5 Innenflaeche</code>. Die Auswahl liegt schon im Archiv. Über das ganze Modell liegt das Maximum sonst an der verklebten Schraube (über 1000 MPa am Übergang vom Schaft zum Kopf, abhängig vom Netz) und sagt nichts über das Rohr.</p>
  </div>

</div>

### Die größte Vergleichsspannung an der Rohrinnenwand in MPa bei einem Druck von 4 MPa

<div class="numeric-question" data-answer="215.3" data-tolerance="5" data-points="5" data-attempts="5" data-hints="Equivalent Stress mit Scoping Method Named Selection, Auswahl P5 Innenflaeche. Abgelesen wird in Tabular Data die Zeile für Zeit 1 (4 MPa), Spalte Maximum.">
</div>

<!-- ENTWURF 08.12.2026 (SM-47, Vorschlag Felix): erst Contact Tool, dann die zwei Eckpunkte mit Directional Deformation statt Probe. Werte und Ort des größten Spalts kommen aus Prüflauf 8 (Vault simulation/p5_flanschrohr/pruefung/P5_Pruefung8.md). Klickweg Contact Tool in Mechanical noch nicht geklickt. Neue Zahlenfrage nur HINTER der Spalt-Frage (q3), sonst verschieben sich die Fragen-IDs. -->
<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Spalt messen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Wo geht die Fuge auf?</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Contact Tool → Contact Tool</code>, im <code>Worksheet</code> nur den Kontakt der Trennfuge anhaken. Das <code>Contact Tool</code> bringt ein <code>Status</code> mit. Dazu <code>Rechtsklick Contact Tool → Insert → Gap</code>, dann auswerten.</p>
    <p><code>Status</code> zeigt, wo die Trennfuge geschlossen ist (<code>Sticking</code>, <code>Sliding</code>) und wo sie aufgeht (<code>Near</code>). <code>Gap</code> zeigt den Spalt zwischen den beiden Flanschflächen an jeder Stelle der Fuge, als negative Zahl (ein Eindringen wäre positiv). In <code>Tabular Data</code> die Zeile für Zeit 1 ablesen, Spalte <code>Minimum</code>: Ihr Betrag ist der größte Spalt in der ganzen Fuge.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Eckpunkte wählen</p>
    <p>Für den Spalt an einer bestimmten Stelle braucht es die Verschiebung in y an den beiden Eckpunkten der Fuge an der Rohrinnenseite, oben und unten. Gemessen wird in der Symmetrieebene quer zum Rohr (z = 0, im Bild beim Koordinatensystem), nicht am freien Rohrende.</p>
    <p>Die beiden Punkte liegen aufeinander und lassen sich einzeln schwer treffen. Tipp: <code>Select Mode → Box Select</code> wählen, schräg auf die Ecke schauen und ein kleines Fenster über beide Punkte ziehen.</p>
    <img src="../images/Spalt_Box_Select.png" alt="Schräger Blick von innen auf das Rohrende in der Symmetrieebene z = 0 mit Koordinatensystem, Auswahl von Punkten im Modus Box Select: Ein kleines Fenster liegt über der Ecke der Fuge an der Rohrinnenseite und erfasst beide Eckpunkte" width="420">
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spalt an den Eckpunkten</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Deformation → Directional</code>, <code>Detailfenster → Geometry</code>: die beiden Punkte übernehmen (<code>Apply</code>), <code>Orientation: Y Axis</code>, dann auswerten.</p>
    <p>In <code>Tabular Data</code> die Zeile für Zeit 1 ablesen: <code>Maximum</code> ist der obere Punkt, <code>Minimum</code> der untere. Der Spalt ist die Differenz.</p>
  </div>

</div>

### Der Spalt an den Eckpunkten (z = 0) in mm bei einem Druck von 4 MPa

<div class="numeric-question" data-answer="0.49" data-tolerance="0.03" data-points="5" data-attempts="5" data-hints="Directional Deformation an den beiden Eckpunkten der Fuge an der Rohrinnenseite in der Symmetrieebene z = 0, Orientation Y Axis. In Tabular Data die Zeile für Zeit 1 (4 MPa): Maximum minus Minimum." data-diagnose="0,658: Das ist nur der obere Punkt (Maximum). Der Spalt ist Maximum minus Minimum. | 0,1655: Das ist nur der untere Punkt (Minimum). Der Spalt ist Maximum minus Minimum.">
</div>

### Der größte Spalt in der Trennfuge (`Contact Tool`) in mm bei einem Druck von 4 MPa

**ENTWURF: Hier kommt die Zahlenfrage hin (`Gap`, Zeit 1, Betrag der Spalte `Minimum`). Sollwert für diese Rechnung fehlt noch; im vorgespannten Fall sind es −0,56114 mm.**

<!-- ENTWURF: Kasten formuliert Felix. Ort bestätigt (Prüflauf 8: Kantenauswertung, dazu Contact Tool im vorgespannten Fall, von Felix nachgeklickt 08.12.). Wert für diese Rechnung fehlt noch. Eventuell Grafik „Spalt entlang der Innenkante“ dazu. -->
!!! tip "Erkenntnis: Zwei Werte für den Spalt"
    - Das `Contact Tool` zeigt den größten Spalt in der ganzen Fuge: **[Wert offen]** mm, an der Rohrinnenseite am Rohrende (z = 100 mm).
    - Die beiden Eckpunkte zeigen den Spalt an einer Stelle: 0,49 mm bei z = 0.
    - Wenn der größte Spalt gefragt ist, dann `Contact Tool` mit `Gap`. Wenn der Spalt an einer bestimmten Stelle gefragt ist, dann die Verschiebung der beiden Punkte dort.

### Welche der Rechnungen ist nichtlinear?

<div class="multiple-choice-question" data-correct="C" data-points="5" data-attempts="2" data-hints="Nichtlinear wird die Rechnung, wenn die Fuge abheben kann. Schauen Sie auf die Zahl der Iterationen im Solver Output.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k1_a" name="p5k1">
      <label for="p5k1_a">Ein Stück: Share Topology</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k1_b" name="p5k1">
      <label for="p5k1_b">Alles verklebt: Kontakte mit <code>Bonded</code> (Verbund)</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k1_c" name="p5k1">
      <label for="p5k1_c">Fuge mit Reibung</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Einordnen: Fuge mit Reibung**

<!-- kraftfluss-schalter:start -->
<div class="sg p5kf">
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
.p5kf{max-width:860px}
#p5kf-vk:checked~.sg-schalter label[for=p5kf-vk]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5kf-rb:checked~.sg-schalter label[for=p5kf-rb]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5kf-rb:focus-visible~.sg-schalter label[for=p5kf-rb]{outline:2px solid #009EE3}
#p5kf-rb:checked~.sg-schalter .p5kf-h0{visibility:visible}
#p5kf-rb:checked~.sg-schalter label[for=p5kf-vk]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
.p5kf .p5kf-vk{display:none}
#p5kf-vk:checked~svg .p5kf-vk,#p5kf-vk:checked~.sg-text .p5kf-vk{display:inline}
.p5kf .p5kf-rb{display:none}
#p5kf-rb:checked~svg .p5kf-rb,#p5kf-rb:checked~.sg-text .p5kf-rb{display:inline}
#p5kf-vk:checked~svg{--kw:0;--fs:0.0005}
#p5kf-rb:checked~svg{--kw:3;--fs:0.9318}
</style>
<input type="radio" name="p5kf-vk" id="p5kf-vk">
<input type="radio" name="p5kf-vk" id="p5kf-rb" checked>
<div class="sg-schalter">
<span class="sg-gruppe"><span class="sg-gtitel">Trennfuge</span><label for="p5kf-vk"><span class="sg-los l p5kf-h0">Zum Vergleich: alles verklebt<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span>Bonded (Verbund)</label><label for="p5kf-rb">Frictional (Reibung)</label></span>
</div>
<svg class="sg-bild" viewBox="0 0 860 380" width="860" role="img" aria-label="Schnitt durch Rohrwand und Flansch mit Schraube, daneben ein Balken für die Kraft in der Schraube. Fuge mit Reibung: Die Fuge geht innen auf, der Flansch kippt um die Außenkante und stützt sich dort mit 18 873 N ab, die Schraube trägt 37 273 N, gut doppelt so viel wie die Betriebskraft von 18 400 N. Alles verklebt: Die Fuge trägt 18 381 N, an der Schraube kommen 19 N an.">
<defs><marker id="p5kf-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5kf-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g style="transform-origin:450px 190px;transform:rotate(calc(var(--kw,0) * 1deg));transition:transform .6s">
<polygon points="176,60 204,60 204,150 450,150 450,190 176,190" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="298" y="132" width="56" height="18" rx="2" fill="#004699"/>
<line x1="190" y1="54" x2="190" y2="18" stroke="#E53009" stroke-width="3" marker-end="url(#p5kf-pr)"/>
<text x="216" y="40" fill="#E53009" font-size="17" font-weight="600">Betriebskraft 18 400 N</text>
</g>
<g style="transform-origin:450px 190px;transform:rotate(calc(var(--kw,0) * -1deg));transition:transform .6s">
<polygon points="176,320 204,320 204,230 450,230 450,190 176,190" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<rect x="298" y="230" width="56" height="18" rx="2" fill="#004699"/>
<line x1="190" y1="326" x2="190" y2="362" stroke="#E53009" stroke-width="3" marker-end="url(#p5kf-pr)"/>
</g>
<rect x="318" y="142" width="16" height="96" fill="#004699"/>
<line class="p5kf-vk" x1="178" y1="190" x2="316" y2="190" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<line class="p5kf-vk" x1="336" y1="190" x2="448" y2="190" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<g class="p5kf-vk" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="150" text-anchor="start">Fuge verklebt:</text><text x="472" y="169" text-anchor="start">Sie trägt 18 381 N</text><path d="M486,176 Q472,186 454,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kf-pn)"/></g>
<g class="p5kf-vk" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="92" text-anchor="start">Am Kopf kommen</text><text x="472" y="111" text-anchor="start">19 N an</text><path d="M468,100 Q420,106 358,140" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kf-pn)"/></g>
<g class="p5kf-vk" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="244" text-anchor="start">An der Mutter</text><text x="472" y="263" text-anchor="start">dieselben 19 N,</text><text x="472" y="282" text-anchor="start">am anderen Ende</text><path d="M468,256 Q420,262 358,240" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kf-pn)"/></g>
<g class="p5kf-rb"><line x1="420" y1="190" x2="448" y2="190" stroke="#009EE3" stroke-width="6" stroke-linecap="round"/><text x="464" y="216" fill="#009EE3" font-size="17" font-weight="600">Fuge drückt:</text><text x="464" y="236" fill="#009EE3" font-size="17" font-weight="600">18 873 N</text></g>
<g class="p5kf-rb" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="140" text-anchor="start">Der Flansch kippt</text><text x="472" y="159" text-anchor="start">um die Außenkante</text><path d="M486,166 Q474,176 454,187" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kf-pn)"/></g>
<g class="p5kf-rb" fill="#7A858B" font-size="16" font-style="italic"><text x="8" y="172" text-anchor="start">Fuge geht innen auf:</text><text x="8" y="191" text-anchor="start">Spalt 0,49 mm</text><path d="M150,186 Q160,190 173,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kf-pn)"/></g>
<circle class="p5kf-rb" cx="180" cy="168" r="7" fill="none" stroke="#E53009" stroke-width="2.5"/>
<g class="p5kf-rb" fill="#7A858B" font-size="16" font-style="italic"><text x="8" y="96" text-anchor="start">Rohrwand biegt sich auf:</text><text x="8" y="115" text-anchor="start">215 MPa statt 66 MPa</text><path d="M120,122 Q150,150 170,164" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kf-pn)"/></g>
<text class="p5kf-rb" x="326" y="274" text-anchor="middle" fill="#004699" font-size="17" font-weight="700">37 273 N</text>
<line x1="620" y1="320" x2="760" y2="320" stroke="#2E3639" stroke-width="1.5"/>
<rect x="650" y="70" width="80" height="250" fill="#004699" style="transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(var(--fs,0));transition:transform .6s"/>
<line x1="620" y1="205.0" x2="760" y2="205.0" stroke="#E53009" stroke-width="1.5" stroke-dasharray="6 5"/>
<text x="766" y="203.0" font-size="15" fill="#E53009">Betriebskraft</text><text x="766" y="221.0" font-size="15" fill="#E53009">18 400 N</text>
<text x="690" y="340" text-anchor="middle" font-size="16" font-weight="600" fill="#004699">Kraft in der</text>
<text x="690" y="358" text-anchor="middle" font-size="16" font-weight="600" fill="#004699">Schraube</text>
<text class="p5kf-vk" x="690" y="311.9" text-anchor="middle" font-size="17" font-weight="700" fill="#004699">19 N</text>
<text class="p5kf-rb" x="690" y="79.0" text-anchor="middle" font-size="17" font-weight="700" fill="#004699">37 273 N</text>
<g class="p5kf-rb" fill="#7A858B" font-size="16" font-style="italic"><text x="500" y="40" text-anchor="start">Gut doppelt so viel</text><text x="500" y="59" text-anchor="start">wie die Betriebskraft</text><path d="M640,52 Q650,56 658,76" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kf-pn)"/></g>
</g>
</svg>
<p class="sg-text">
<span class="p5kf-vk"><strong>Alles verklebt:</strong> Die Fuge hält die Schalen zusammen, die Schraube trägt fast nichts.</span>
<span class="p5kf-rb"><strong>Fuge mit Reibung:</strong> Die Schraube trägt die Betriebskraft und dazu die Kraft, mit der sich der Flansch außen abstützt: 18 400 N + 18 873 N = 37 273 N.</span>
</p>
</div>
<!-- kraftfluss-schalter:ende -->

<figure style="text-align:center;">
  <img src="../images/Fuge_Reibung_Innenwand.png" alt="Vergleichsspannung an der Rohrinnenwand mit Fuge mit Reibung bei 4 MPa, Verformung 9,9-fach überhöht: Die Fuge steht offen, das Maximum von 215 MPa liegt an der Fugenkante in Höhe der Schraube" width="700">
  <figcaption>„Fuge mit Reibung“ bei 4 MPa: Die Rohrwand biegt sich an der offenen Fuge auf, die größte Spannung liegt in Höhe der Schraube</figcaption>
</figure>

| Rechnung | Trennfuge | Rechnung | Spalt innen | Spannung Rohrinnenwand | Schraubenkraft |
|---|---|---|---|---|---|
| Ein Stück | ein Körper | linear | 0 | 66,2 MPa | nicht ablesbar |
| Alles verklebt | `Bonded` (Verbund) | linear | 0 | 66,3 MPa | 19 N |
| **Fuge mit Reibung** | **`Frictional` (Reibung), 0,12** | **nichtlinear** | **0,49 mm** | **215 MPa** | **37 273 N** |

!!! tip "Erkenntnis: Nichtlinear gerechnet, trotzdem eine Gerade"
    - Der Test zeigt wieder den Faktor 2: 37 273 N bei 4 MPa, 74 547 N bei 8 MPa.
    - Der Grund: Die Fuge ist von der ersten Last an offen. Danach ändert sich nicht mehr, wo sie trägt, also bleibt die Steifigkeit gleich.
    - Im Bild der Feder: Gegenüber „Alles verklebt“ ist es eine weichere Feder, aber es bleibt dieselbe.
    - Wenn sich erst unterwegs ändert, wo die Fuge trägt, dann gibt es keine Gerade mehr. Das rechnen Sie bei [Schraube vorgespannt](../02_Schraube/Vorspannung.md#5-der-test-druck-verdoppeln).

</div>
