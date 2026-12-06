---
icon: material/layers-outline
hide:
  - toc
sektion: Kontakte
title: Flanschrohr
order: 50
kurz: "Ein Modell für alle Rechnungen: erst als ein Stück, und was linear heißt"
thumb: images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-layers-outline: Flanschrohr

Das Flanschrohr ist das Beispiel dieses Praktikums: An ihm sehen Sie den Unterschied zwischen `Share Topology` und Kontakten, und an ihm berechnen Sie die Schraube.

Ein Rohr ist längs in zwei Halbschalen geteilt, wie eine Rohrschelle. Seitliche Flansche halten die Schalen mit vier Schrauben M10 zusammen, innen steht Druck.

<figure style="text-align:center;">
  <img src="../images/Flanschrohr_Viertel.png" alt="Querschnitt und Draufsicht des Flanschrohrs: Rohr außen 100 mm, Wand 4 mm, 200 mm lang, Flansche 2 mal 8 mm dick und 35 mm breit, vier Schrauben M10 bei 50 mm von der Mitte; modelliert wird ein Viertel mit einer Schraube" width="900">
</figure>

### Gegeben: Archiv mit Geometrie, Material, Netz, Lagerung und Last

[:material-paperclip: Flanschrohr.wbpz](assets/Flanschrohr.wbpz)

Ergebnisse und Auswertungen legen Sie selbst an. Wie das Archiv importiert wird, steht in [Praktikum 2, Übung 1](../../P2_Geometrie_Randbedingungen/01_Geometrie_anpassen/Uebung-1.md#archiv-importieren).

Nur die Geometrie, zum Selbstaufbauen: [:material-paperclip: Flanschrohr_Viertel.step](assets/Flanschrohr_Viertel.step), Netzgröße 2 mm.

### Geometrie und Material

- Drei Körper: obere Halbschale mit Flansch, untere Halbschale mit Flansch, Schraube mit Kopf und Mutter (ein Körper, ohne Gewinde, Loch 11 mm)
- Stahl (`Structural Steel`) für alle Körper

### Randbedingungen

- Symmetrie an den beiden Schnittflächen ([Praktikum 4](../../P4_Abstraktionen/01_Symmetrie/Umsetzung.md))
- Lager: an einem Eckpunkt der unteren Halbschale, unten in beiden Symmetrieebenen, nur die Verschiebung quer zur Trennfuge gesperrt (`Displacement`, y = 0)
- Innendruck: 4 MPa an der Innenfläche beider Halbschalen (`Pressure`)

??? info "Warum das Lager y = 0?"
    Die Symmetrie hält die Halbschalen nur in x und z. Quer zur Fuge (y) könnten beide Schalen zusammen wegfliegen. Das Lager hält die untere Schale an einem Punkt fest. Ein Punkt reicht und legt nur die Lage fest: Das Rohr kann sich unter Druck frei aufweiten. Weil der Innendruck im Gleichgewicht ist, trägt das Lager nichts. Die obere Schale hängt nur an Schraube und Kontakt.

## Ein Stück: mit Share Topology

<!-- rechnung-ein-stueck:start -->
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
<span class="">Share Topology: <b>an</b></span>
</div>
<svg viewBox="0 0 780 340" width="600" role="img" aria-label="Flansch mit Schraube unter Zug, ein Netz mit gemeinsamen Knoten, die Fuge bleibt zu">
<defs><marker id="p5stpf" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker>
<marker id="p5sthw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g class="p5st-a"><g transform="translate(0 170)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="1 1;1 1;1 1.06;1 1.06;1 1"/><g transform="translate(0 -170)">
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
<line x1="168" y1="50" x2="168" y2="16" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="36" fill="#E53009" font-size="17">Zug</text>
<polygon points="150,170 560,170 560,214 186,214 186,284 150,284" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="201.2" y1="170" x2="201.2" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="252.5" y1="170" x2="252.5" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="303.8" y1="170" x2="303.8" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="406.2" y1="170" x2="406.2" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="457.5" y1="170" x2="457.5" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="508.8" y1="170" x2="508.8" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="192" x2="560" y2="192" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="237" x2="186" y2="237" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="260" x2="186" y2="260" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="214" x2="186" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="168" y1="290" x2="168" y2="324" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="316" fill="#E53009" font-size="17">Zug</text><polygon points="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0" fill="#004699"/><rect x="420" y="112" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="112" x2="431" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="112" x2="449" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="126" x2="459" y2="126" stroke="#00964E" stroke-width="5" stroke-linecap="round"/><rect x="420" y="214" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="214" x2="431" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="214" x2="449" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="214" x2="459" y2="214" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
</g><circle cx="150.0" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="201.2" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="252.5" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="303.8" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="355.0" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="406.2" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="457.5" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="508.8" cy="0" r="4.5" fill="#2E3639"/>
<circle cx="560.0" cy="0" r="4.5" fill="#2E3639"/></g></g></g>
</g>
</svg>
</div>
<!-- rechnung-ein-stueck:ende -->

Im Archiv ist `Share Topology` eingeschaltet, wie in den bisherigen Praktika. Lager und Innendruck (4 MPa) sind schon angelegt. So sehen Sie nach, wo `Share Topology` eingestellt ist:

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Share Topology in SpaceClaim ein- und ausschalten">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">SpaceClaim öffnen</p>
    <p><code>Rechtsklick Geometry → Edit Geometry in SpaceClaim</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Einstellung ansehen</p>
    <p>Im Strukturbaum die oberste Komponente auswählen, im Fenster <code>Properties</code> steht <code>Share Topology: Share</code>. Ausschalten mit <code>None</code>, danach SpaceClaim schließen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">In Mechanical aktualisieren</p>
    <p>Nach jeder Änderung in SpaceClaim: <code>Reiter Home → Update Geometry from Source</code>, dann neu vernetzen.</p>
  </div>

</div>

Mit `Share Topology` steht unter `Connections` kein Kontakt. Im Archiv fehlen die Ergebnisse: Legen Sie `Total Deformation` und `Equivalent Stress` selbst an und rechnen Sie.

### Die größte Gesamtverformung in mm

<div class="numeric-question" data-answer="0.03288" data-tolerance="0.001" data-points="5" data-attempts="5" data-hints="Archiv unverändert gerechnet? Share Topology auf Share, Netzgröße 2 mm, Structural Steel, Innendruck 4 MPa. Abgelesen wird das Maximum von Total Deformation.">
</div>

### Die größte Vergleichsspannung in MPa

<div class="numeric-question" data-diagramm="p5lin" data-diagramm-x="4" data-answer="66.19" data-tolerance="1.3" data-points="5" data-attempts="5" data-hints="Archiv unverändert gerechnet? Share Topology auf Share, Netzgröße 2 mm, Structural Steel, Innendruck 4 MPa. Abgelesen wird das Maximum von Equivalent Stress.">
</div>

<div class="solution-images" markdown="1">

**Einordnen: Ein Stück**

- Die Flansche sind ein Stück: Die Fuge kann nicht aufgehen.
- Die größte Vergleichsspannung liegt deshalb an der Rohrinnenwand: Solange die Fuge zu bleibt, trägt das Rohr den Druck wie ein Rohr aus einem Stück.
- 66 MPa ist Ihr Vergleichswert für die folgenden Rechnungen.

</div>

## Was heißt linear?

Rechnen Sie dasselbe Modell mit doppeltem Druck, als zweiten Lastschritt. Welche Spannung erwarten Sie bei 8 MPa?

!!! info "Neu: Lastschritte"
    - Ein Lastschritt ist ein Abschnitt der Rechnung mit eigenen Lastwerten. Mechanical rechnet die Schritte nacheinander.
    - Die Zeit (`Time`) zählt nur die Schritte: Schritt 1 endet bei Zeit 1, Schritt 2 bei Zeit 2.

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Zwei Lastschritte anlegen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Zahl der Lastschritte auf 2 stellen</p>
    <p><code>Strukturbaum → Analysis Settings</code>, dann <code>Detailfenster → Step Controls → Number Of Steps: 2</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Last je Schritt eintragen</p>
    <p>Den Innendruck auswählen, im Fenster <code>Tabular Data</code>: Zeit 1 = 4 MPa, Zeit 2 = 8 MPa</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Ergebnis je Schritt ablesen</p>
    <p>Nach dem Lösen ein Ergebnis auswählen. Im Fenster <code>Tabular Data</code> stehen Minimum und Maximum für Zeit 1 und Zeit 2, im Fenster <code>Graph</code> als Kurve. <code>Rechtsklick auf eine Zeile → Retrieve This Result</code> zeigt das Farbbild zu dieser Zeit.</p>
  </div>

</div>

Verformung ansehen: im wahren Maßstab und überhöht, Klickwege unter [Ergebnisse prüfen](../03_Auswertung/Pruefen.md#verformung-ausgangsgeometrie-und-mastab).

<div class="wd-reihe" markdown="1">
<div class="wd-links" markdown="1">

### Die größte Vergleichsspannung bei 8 MPa (Zeit 2) in MPa

<div class="numeric-question" data-diagramm="p5lin" data-diagramm-x="8" data-answer="132.38" data-tolerance="2.6" data-points="5" data-attempts="5" data-hints="Equivalent Stress auswählen, im Fenster Tabular Data die Zeile für Zeit 2 lesen, Spalte Maximum. Steht dort nur eine Zeile, dann fehlt der zweite Lastschritt.">
</div>

</div>
<div class="wertediagramm" data-diagramm="p5lin" data-x-titel="Innendruck in MPa" data-y-titel="größte Vergleichsspannung in MPa" data-x-max="10" data-y-max="200" data-frage="Wo landet der Punkt|bei 8 MPa?" data-erkenntnis="Doppelter Druck, doppelte Spannung:|eine Gerade durch den Ursprung"></div>
</div>

<div class="solution-images" markdown="1">

**Einordnen: zwei Lastschritte**

| Ein Stück | Zeit 1 (4 MPa) | Zeit 2 (8 MPa) | Faktor |
|---|---|---|---|
| größte Gesamtverformung | 0,0329 mm | 0,0658 mm | 2,00 |
| größte Vergleichsspannung | 66,2 MPa | 132,4 MPa | 2,00 |

<figure style="text-align:center;">
  <img src="../images/Linear_Graph.png" alt="Fenster Graph der Gesamtverformung: Maximum, Mittelwert und Minimum bei Zeit 1 und Zeit 2, das Maximum steigt von 0,033 auf 0,066 mm" width="560">
  <figcaption>Fenster <code>Graph</code> der Gesamtverformung: grün das Maximum, blau der Mittelwert, rot das Minimum</figcaption>
</figure>

- Alle Werte verdoppeln sich.
- Die Kurve hat nur bei Zeit 1 und 2 Punkte: ein Ergebnis je Lastschritt.

<!-- linear-last:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 400" width="860" style="max-width:100%;height:auto" role="img" aria-label="Links: Druck 4 MPa ergibt 66,2 MPa, Druck 8 MPa ergibt 132,4 MPa, beides mal 2. Rechts: Spannung über dem Druck als Gerade durch den Ursprung. Ein gerechneter Punkt legt die Gerade fest. Bei 250 MPa liegt die Streckgrenze, darüber gilt die Gerade nicht mehr. Sie endet auch, wenn die Verformung groß wird oder ein Kontakt aufgeht.">
<defs><marker id="p5ll-p009EE3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5ll-p7A858B" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="15" fill="#2E3639">
<text x="95" y="40" text-anchor="middle" font-weight="700" fill="#022541">Innendruck</text>
<text x="305" y="40" text-anchor="middle" font-weight="700" fill="#022541">größte Vergleichsspannung</text>
<rect x="30" y="60" width="130" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="95" y="82" text-anchor="middle" font-size="14" fill="#7A858B">Last</text><text x="95" y="112" text-anchor="middle" font-size="24" font-weight="700" fill="#022541">4 MPa</text>
<rect x="230" y="60" width="150" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="305" y="82" text-anchor="middle" font-size="14" fill="#7A858B">Ergebnis</text><text x="305" y="112" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">66,2 MPa</text>
<path d="M168,93 H218" fill="none" stroke="#7A858B" stroke-width="2" marker-end="url(#p5ll-p7A858B)"/>
<rect x="30" y="230" width="130" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="95" y="252" text-anchor="middle" font-size="14" fill="#7A858B">Last</text><text x="95" y="282" text-anchor="middle" font-size="24" font-weight="700" fill="#022541">8 MPa</text>
<rect x="230" y="230" width="150" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="305" y="252" text-anchor="middle" font-size="14" fill="#7A858B">Ergebnis</text><text x="305" y="282" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">132,4 MPa</text>
<path d="M168,263 H218" fill="none" stroke="#7A858B" stroke-width="2" marker-end="url(#p5ll-p7A858B)"/>
<path d="M95,134 V222" fill="none" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-p009EE3)"/><text x="107" y="187" text-anchor="start" font-size="22" font-weight="700" fill="#009EE3">× 2</text>
<path d="M305,134 V222" fill="none" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-p009EE3)"/><text x="317" y="187" text-anchor="start" font-size="22" font-weight="700" fill="#009EE3">× 2</text>
<text x="205" y="336" text-anchor="middle" font-size="16" fill="#2E3639">Gilt für jedes Ergebnis an jeder Stelle,</text>
<text x="205" y="356" text-anchor="middle" font-size="16" fill="#2E3639">auch für die Verformung.</text>
<rect x="470" y="30" width="360.0" height="77.8" fill="#E53009" opacity="0.08"/>
<text x="470.0" y="344.0" text-anchor="middle">0</text>
<text x="542.0" y="344.0" text-anchor="middle">4</text>
<text x="614.0" y="344.0" text-anchor="middle">8</text>
<text x="686.0" y="344.0" text-anchor="middle">12</text>
<text x="758.0" y="344.0" text-anchor="middle">16</text>
<text x="830.0" y="344.0" text-anchor="middle">20</text>
<line x1="470" y1="324.0" x2="830.0" y2="324.0" stroke="#E2E8EC"/>
<text x="462" y="329.0" text-anchor="end">0</text>
<line x1="470" y1="237.5" x2="830.0" y2="237.5" stroke="#E2E8EC"/>
<text x="462" y="242.5" text-anchor="end">100</text>
<line x1="470" y1="151.1" x2="830.0" y2="151.1" stroke="#E2E8EC"/>
<text x="462" y="156.1" text-anchor="end">200</text>
<line x1="470" y1="64.6" x2="830.0" y2="64.6" stroke="#E2E8EC"/>
<text x="462" y="69.6" text-anchor="end">300</text>
<path d="M470,30 V324.0 H830.0" fill="none" stroke="#2E3639" stroke-width="1.5"/>
<text x="650.0" y="368.0" text-anchor="middle" font-weight="600" fill="#022541">Innendruck in MPa</text>
<text x="422" y="177.0" text-anchor="middle" font-weight="600" fill="#022541" transform="rotate(-90 422 177.0)">größte Vergleichsspannung in MPa</text>
<line x1="470" y1="107.8" x2="830.0" y2="107.8" stroke="#E53009" stroke-width="2" stroke-dasharray="7 5"/>
<text x="480" y="99.8" font-weight="700" fill="#E53009">Streckgrenze 250 MPa</text>
<line x1="470.0" y1="324.0" x2="741.9" y2="107.8" stroke="#009EE3" stroke-width="3"/>
<line x1="741.9" y1="107.8" x2="839.8" y2="30.0" stroke="#009EE3" stroke-width="3" stroke-dasharray="3 6"/>
<circle cx="542.0" cy="266.8" r="7" fill="#009EE3"/>
<circle cx="614.0" cy="209.5" r="6" fill="#fff" stroke="#009EE3" stroke-width="3"/>
<g fill="#7A858B" font-size="15" font-style="italic">
<text x="556.0" y="282.8">gerechnet: 4 MPa</text>
<text x="628.0" y="223.5">8 MPa liegt auf der Geraden</text>
<text x="727.9" y="61.8" text-anchor="end" fill="#E53009">Der Stahl fließt:</text>
<text x="727.9" y="79.8" text-anchor="end" fill="#E53009">Die Gerade gilt nicht mehr</text>
<text x="824.0" y="270.4" text-anchor="end">Sie endet auch, wenn die</text>
<text x="824.0" y="288.4" text-anchor="end">Verformung groß wird</text>
<text x="824.0" y="306.4" text-anchor="end">oder ein Kontakt aufgeht</text>
</g>
<text x="470" y="392" font-size="12" fill="#7A858B">Modell „Ein Stück“, Prüflauf 3 im Pool, 04.12.2026 · P5_Linear_Grafik.py</text>
</g>
</svg>
</figure>
<!-- linear-last:ende -->

!!! tip "Erkenntnis: Das heißt linear"
    - Wenn eine Rechnung linear ist, dann verdoppelt sich mit der Last jedes Ergebnis an jeder Stelle.
    - Wenn eine Rechnung linear ist, dann genügt ein Lastschritt: Jede andere Last liegt auf der Geraden durch den Ursprung.
    - Die lineare Rechnung nimmt an, dass diese Gerade immer weiter gilt. Das stimmt nur in Grenzen:
        - Wenn die Spannung die Streckgrenze erreicht (`Structural Steel`: 250 MPa), dann fließt der Stahl.
        - Wenn die Verformung groß wird gegenüber den Abmessungen des Bauteils, dann ändern sich Form und Hebelarme.
        - Wenn ein Kontakt aufgehen kann, dann ändert sich, wo die Bauteile tragen. Das ist der nächste Schritt.
    - Wenn eine dieser Grenzen erreicht ist, dann rechnet die lineare Rechnung trotzdem auf der Geraden weiter, und das Ergebnis stimmt nicht mehr. Mehr dazu: [Nichtlinearitäten](../04_Ausblick/Nichtlinearitaeten.md).

<!-- linear-steifigkeit:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 440" width="860" style="max-width:100%;height:auto" role="img" aria-label="Doppelter E-Modul bei gleicher Last: Die Verformung halbiert sich von 0,0329 auf 0,0164 mm, die Spannung bleibt bei 66,2 MPa. Das gilt, wenn die Last ein Druck oder eine Kraft ist. Ist die Last eine vorgegebene Verschiebung, dann bleibt die Verformung gleich und die Spannung verdoppelt sich.">
<defs><marker id="p5ls-p009EE3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5ls-p7A858B" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5ls-p022541" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#022541"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="15" fill="#2E3639">
<text x="40" y="26" font-size="17" font-weight="700" fill="#022541">Last ist ein Druck oder eine Kraft (hier: Innendruck 4 MPa)</text>
<text x="150" y="56" text-anchor="middle" font-weight="700" fill="#022541">E-Modul</text>
<text x="430" y="56" text-anchor="middle" font-weight="700" fill="#022541">größte Gesamtverformung</text>
<text x="710" y="56" text-anchor="middle" font-weight="700" fill="#022541">größte Vergleichsspannung</text>
<rect x="40" y="68" width="220" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="150" y="90" text-anchor="middle" font-size="14" fill="#7A858B">Stahl</text><text x="150" y="120" text-anchor="middle" font-size="24" font-weight="700" fill="#022541">200 000 MPa</text>
<rect x="320" y="68" width="220" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="430" y="90" text-anchor="middle" font-size="14" fill="#7A858B">bei 4 MPa</text><text x="430" y="120" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">0,0329 mm</text>
<rect x="600" y="68" width="220" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="710" y="90" text-anchor="middle" font-size="14" fill="#7A858B">bei 4 MPa</text><text x="710" y="120" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">66,2 MPa</text>
<rect x="40" y="212" width="220" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="150" y="234" text-anchor="middle" font-size="14" fill="#7A858B">doppelt so steif</text><text x="150" y="264" text-anchor="middle" font-size="24" font-weight="700" fill="#022541">400 000 MPa</text>
<rect x="320" y="212" width="220" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="430" y="234" text-anchor="middle" font-size="14" fill="#7A858B">bei 4 MPa</text><text x="430" y="264" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">0,0164 mm</text>
<rect x="600" y="212" width="220" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/><text x="710" y="234" text-anchor="middle" font-size="14" fill="#7A858B">bei 4 MPa</text><text x="710" y="264" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">66,2 MPa</text>
<path d="M150,142 V204" fill="none" stroke="#022541" stroke-width="3" marker-end="url(#p5ls-p022541)"/><text x="162" y="182" text-anchor="start" font-size="22" font-weight="700" fill="#022541">× 2</text>
<path d="M430,142 V204" fill="none" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ls-p009EE3)"/><text x="442" y="182" text-anchor="start" font-size="22" font-weight="700" fill="#009EE3">÷ 2</text>
<path d="M710,142 V204" fill="none" stroke="#7A858B" stroke-width="3" marker-end="url(#p5ls-p7A858B)"/><text x="722" y="182" text-anchor="start" font-size="22" font-weight="700" fill="#7A858B">bleibt gleich</text>
<line x1="40" y1="306" x2="820" y2="306" stroke="#E2E8EC"/>
<text x="40" y="336" font-size="17" font-weight="700" fill="#E53009">Achtung: Ist die Last eine vorgegebene Verschiebung, dann ist es umgekehrt</text>
<rect x="40" y="352" width="220" height="44" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="150" y="382" text-anchor="middle" font-size="22" font-weight="700" fill="#022541">× 2</text>
<rect x="320" y="352" width="220" height="44" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="430" y="382" text-anchor="middle" font-size="22" font-weight="700" fill="#7A858B">bleibt gleich</text>
<rect x="600" y="352" width="220" height="44" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="710" y="382" text-anchor="middle" font-size="22" font-weight="700" fill="#E53009">× 2</text>
<text x="40" y="432" font-size="12" fill="#7A858B">Zeile „Stahl“: Modell „Ein Stück“, Prüflauf 3 im Pool, 04.12.2026. Zweite Zeile und die Faktoren bei vorgegebener Verschiebung umgerechnet · P5_Linear_Grafik.py</text>
</g>
</svg>
</figure>
<!-- linear-steifigkeit:ende -->

!!! tip "Erkenntnis: Auch die Steifigkeit wirkt linear"
    - Wenn die Last eine Kraft oder ein Druck ist und der E-Modul doppelt so groß, dann ist die Verformung halb so groß.
    - Wenn die Last eine Kraft oder ein Druck ist und alle Bauteile denselben Werkstoff haben, dann ändert der E-Modul die Spannung nicht.
    - Wenn die Last eine vorgegebene Verschiebung ist (`Displacement`), dann ist es umgekehrt: Die Verformung bleibt, und die Spannung verdoppelt sich mit dem E-Modul.

</div>

Weiter mit dem ersten Kontakt: [Linearer Kontakt](Kontakt_linear.md).
