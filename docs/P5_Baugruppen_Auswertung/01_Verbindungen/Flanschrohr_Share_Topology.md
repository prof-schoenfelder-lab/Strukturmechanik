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
<svg viewBox="0 0 860 380" width="860" style="max-width:100%;height:auto" role="img" aria-label="Links: Druck 4 MPa ergibt 66,2 MPa, Druck 8 MPa ergibt 132,4 MPa, beides mal 2. Rechts: Spannung über dem Druck als Gerade durch den Ursprung, mit den Punkten bei 4 und 8 MPa.">
<defs><marker id="p5ll-p009EE3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5ll-p7A858B" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<text x="95.0" y="40.0" text-anchor="middle" font-size="16" font-weight="700" fill="#022541">Innendruck</text>
<text x="305.0" y="40.0" text-anchor="middle" font-size="16" font-weight="700" fill="#022541">größte Vergleichsspannung</text>
<rect x="30" y="60" width="130" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="95.0" y="82.0" text-anchor="middle" font-size="14" fill="#7A858B">Last</text>
<text x="95.0" y="112.0" text-anchor="middle" font-size="24" font-weight="700" fill="#022541">4 MPa</text>
<rect x="230" y="60" width="150" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="305.0" y="82.0" text-anchor="middle" font-size="14" fill="#7A858B">Ergebnis</text>
<text x="305.0" y="112.0" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">66,2 MPa</text>
<path d="M168.0,93.0 L216.0,93.0" fill="none" stroke="#7A858B" stroke-width="2" marker-end="url(#p5ll-p7A858B)"/>
<rect x="30" y="230" width="130" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="95.0" y="252.0" text-anchor="middle" font-size="14" fill="#7A858B">Last</text>
<text x="95.0" y="282.0" text-anchor="middle" font-size="24" font-weight="700" fill="#022541">8 MPa</text>
<rect x="230" y="230" width="150" height="66" rx="6" fill="#F2F6F9" stroke="#E2E8EC"/>
<text x="305.0" y="252.0" text-anchor="middle" font-size="14" fill="#7A858B">Ergebnis</text>
<text x="305.0" y="282.0" text-anchor="middle" font-size="24" font-weight="700" fill="#009EE3">132,4 MPa</text>
<path d="M168.0,263.0 L216.0,263.0" fill="none" stroke="#7A858B" stroke-width="2" marker-end="url(#p5ll-p7A858B)"/>
<path d="M95.0,134.0 L95.0,224.0" fill="none" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-p009EE3)"/>
<text x="107.0" y="186.0" text-anchor="start" font-size="22" font-weight="700" fill="#009EE3">× 2</text>
<path d="M305.0,134.0 L305.0,224.0" fill="none" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-p009EE3)"/>
<text x="317.0" y="186.0" text-anchor="start" font-size="22" font-weight="700" fill="#009EE3">× 2</text>
<text x="480.0" y="324.0" text-anchor="middle" font-size="15" fill="#2E3639">0</text>
<text x="550.0" y="324.0" text-anchor="middle" font-size="15" fill="#2E3639">2</text>
<text x="620.0" y="324.0" text-anchor="middle" font-size="15" fill="#2E3639">4</text>
<text x="690.0" y="324.0" text-anchor="middle" font-size="15" fill="#2E3639">6</text>
<text x="760.0" y="324.0" text-anchor="middle" font-size="15" fill="#2E3639">8</text>
<text x="830.0" y="324.0" text-anchor="middle" font-size="15" fill="#2E3639">10</text>
<line x1="480" y1="304.0" x2="830.0" y2="304.0" stroke="#E2E8EC"/>
<text x="472.0" y="309.0" text-anchor="end" font-size="15" fill="#2E3639">0</text>
<line x1="480" y1="235.5" x2="830.0" y2="235.5" stroke="#E2E8EC"/>
<text x="472.0" y="240.5" text-anchor="end" font-size="15" fill="#2E3639">50</text>
<line x1="480" y1="167.0" x2="830.0" y2="167.0" stroke="#E2E8EC"/>
<text x="472.0" y="172.0" text-anchor="end" font-size="15" fill="#2E3639">100</text>
<line x1="480" y1="98.5" x2="830.0" y2="98.5" stroke="#E2E8EC"/>
<text x="472.0" y="103.5" text-anchor="end" font-size="15" fill="#2E3639">150</text>
<line x1="480" y1="30.0" x2="830.0" y2="30.0" stroke="#E2E8EC"/>
<text x="472.0" y="35.0" text-anchor="end" font-size="15" fill="#2E3639">200</text>
<path d="M480,30 V304.0 H830.0" fill="none" stroke="#2E3639" stroke-width="1.5"/>
<text x="655.0" y="348.0" text-anchor="middle" font-size="15" font-weight="700" fill="#022541">Innendruck in MPa</text>
<text x="430" y="167.0" text-anchor="middle" font-size="15" font-weight="700" fill="#022541" transform="rotate(-90 430 167.0)">größte Vergleichsspannung in MPa</text>
<line x1="480.0" y1="304.0" x2="830.0" y2="77.3" stroke="#009EE3" stroke-width="3"/>
<circle cx="620.0" cy="213.3" r="7" fill="#009EE3"/>
<text x="632.0" y="233.3" text-anchor="start" font-size="16" font-weight="700" fill="#022541">66,2</text>
<circle cx="760.0" cy="122.6" r="7" fill="#009EE3"/>
<text x="772.0" y="142.6" text-anchor="start" font-size="16" font-weight="700" fill="#022541">132,4</text>
<text x="494.0" y="46.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">eine Gerade</text>
<text x="494.0" y="65.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">durch den Ursprung</text>
<text x="480.0" y="372.0" text-anchor="start" font-size="12" fill="#7A858B">Modell „Ein Stück“, Prüflauf 3 im Pool, 04.12.2026 · P5_Linear_Grafik.py</text>
</g>
</svg>
</figure>
<!-- linear-last:ende -->

!!! tip "Erkenntnis: Das heißt linear"
    - Wenn eine Rechnung linear ist, dann verdoppelt sich mit der Last jedes Ergebnis an jeder Stelle.
    - Wenn eine Rechnung linear ist, dann genügt ein Lastschritt: Jede andere Last liegt auf der Geraden durch den Ursprung.

**Warum ist das so? Das Bild der Feder**

Ein lineares Modell verhält sich wie eine Feder, die immer gleich steif ist:

<!-- linear-feder:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 250" width="860" style="max-width:100%;height:auto" role="img" aria-label="Dieselbe Feder zweimal: Die Kraft F dehnt sie um den Weg u, die doppelte Kraft um den doppelten Weg.">
<defs><marker id="p5lf-p009EE3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5lf-pE53009" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<line x1="70" y1="40" x2="70" y2="100" stroke="#2E3639" stroke-width="3"/>
<line x1="70" y1="40" x2="60" y2="50" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="52" x2="60" y2="62" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="64" x2="60" y2="74" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="76" x2="60" y2="86" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="88" x2="60" y2="98" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="70.0,70.0 82.0,70.0 94.6,57.0 119.7,83.0 144.8,57.0 169.9,83.0 195.0,57.0 220.1,83.0 245.2,57.0 270.3,83.0 295.4,57.0 308.0,70.0 320.0,70.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="320.0" y="52" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M350.0,70.0 L420.0,70.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5lf-pE53009)"/>
<text x="385.0" y="58.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">F</text>
<line x1="240" y1="44" x2="240" y2="114" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M243.0,108.0 L317.0,108.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5lf-p009EE3)" marker-start="url(#p5lf-p009EE3)"/>
<text x="280.0" y="130.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u</text>
<line x1="70" y1="150" x2="70" y2="210" stroke="#2E3639" stroke-width="3"/>
<line x1="70" y1="150" x2="60" y2="160" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="162" x2="60" y2="172" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="174" x2="60" y2="184" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="186" x2="60" y2="196" stroke="#2E3639" stroke-width="1.2"/>
<line x1="70" y1="198" x2="60" y2="208" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="70.0,180.0 82.0,180.0 99.0,167.0 133.0,193.0 167.0,167.0 201.0,193.0 235.0,167.0 269.0,193.0 303.0,167.0 337.0,193.0 371.0,167.0 388.0,180.0 400.0,180.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="400.0" y="162" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M430.0,180.0 L570.0,180.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5lf-pE53009)"/>
<text x="500.0" y="168.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">2 F</text>
<line x1="240" y1="154" x2="240" y2="224" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M243.0,218.0 L397.0,218.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5lf-p009EE3)" marker-start="url(#p5lf-p009EE3)"/>
<text x="320.0" y="240.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">2 u</text>
<text x="600.0" y="96.0" text-anchor="start" font-size="20" font-weight="700" fill="#022541">Dieselbe Feder:</text>
<text x="600.0" y="124.0" text-anchor="start" font-size="20" fill="#2E3639">doppelte Kraft,</text>
<text x="600.0" y="150.0" text-anchor="start" font-size="20" fill="#2E3639">doppelter Weg</text>
<text x="600.0" y="196.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">Die Steifigkeit bleibt gleich,</text>
<text x="600.0" y="216.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">egal wie stark man zieht.</text>
</g>
</svg>
</figure>
<!-- linear-feder:ende -->

$$
F = k \cdot u
$$

- $F$: Kraft an der Feder in N
- $k$: Steifigkeit der Feder in N/mm
- $u$: Weg, um den sich die Feder dehnt, in mm

Am Bauteil ist die Kraft die Last und der Weg die Verformung. Die Steifigkeit kommt aus Geometrie, Werkstoff und Lagerung.

!!! tip "Erkenntnis: Linear heißt, das Modell bleibt gleich steif"
    - Wenn die Steifigkeit bei jeder Last dieselbe ist, dann ist die Rechnung linear.
    - Wenn sich mit der Last etwas am Modell ändert, zum Beispiel weil eine Fuge aufgeht, dann ändert sich die Steifigkeit: Die Rechnung ist nichtlinear, und die Gerade gilt nicht mehr.
    - Das probieren Sie in den nächsten Schritten aus, immer mit demselben Test: Last verdoppeln.

**Und wenn das Bauteil steifer ist?**

Dieselbe Feder beantwortet auch, was ein steiferer Werkstoff ändert. Es kommt darauf an, was vorgegeben ist:

<!-- linear-steifigkeit:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 330" width="860" style="max-width:100%;height:auto" role="img" aria-label="Links ist die Kraft vorgegeben: Die doppelt so steife Feder dehnt sich nur halb so weit, die Kraft bleibt gleich. Rechts ist der Weg vorgegeben: Der Weg bleibt gleich, die doppelt so steife Feder braucht die doppelte Kraft.">
<defs><marker id="p5ls-p009EE3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5ls-pE53009" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<rect x="20" y="8" width="400" height="314" rx="8" fill="none" stroke="#E2E8EC"/>
<text x="220.0" y="36.0" text-anchor="middle" font-size="20" font-weight="700" fill="#022541">Kraft vorgegeben</text>
<text x="220.0" y="58.0" text-anchor="middle" font-size="15" fill="#7A858B">Last ist eine Kraft oder ein Druck</text>
<line x1="50" y1="82" x2="50" y2="142" stroke="#2E3639" stroke-width="3"/>
<line x1="50" y1="82" x2="40" y2="92" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="94" x2="40" y2="104" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="106" x2="40" y2="116" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="118" x2="40" y2="128" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="130" x2="40" y2="140" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="50.0,112.0 62.0,112.0 71.2,99.0 89.7,125.0 108.1,99.0 126.6,125.0 145.0,99.0 163.4,125.0 181.9,99.0 200.3,125.0 218.8,99.0 228.0,112.0 240.0,112.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="240.0" y="94" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M270.0,112.0 L340.0,112.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="305.0" y="100.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">F</text>
<line x1="160" y1="86" x2="160" y2="156" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M163.0,150.0 L237.0,150.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="200.0" y="172.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u</text>
<text x="54.0" y="76.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">Feder</text>
<line x1="50" y1="184" x2="50" y2="244" stroke="#2E3639" stroke-width="3"/>
<line x1="50" y1="184" x2="40" y2="194" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="196" x2="40" y2="206" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="208" x2="40" y2="218" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="220" x2="40" y2="230" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="232" x2="40" y2="242" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="50.0,214.0 62.0,214.0 69.0,201.0 83.0,227.0 97.0,201.0 111.0,227.0 125.0,201.0 139.0,227.0 153.0,201.0 167.0,227.0 181.0,201.0 188.0,214.0 200.0,214.0" fill="none" stroke="#022541" stroke-width="5" stroke-linejoin="round"/>
<rect x="200.0" y="196" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M230.0,214.0 L300.0,214.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="265.0" y="202.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">F</text>
<line x1="160" y1="188" x2="160" y2="258" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M163.0,252.0 L197.0,252.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="180.0" y="274.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u / 2</text>
<text x="54.0" y="178.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">doppelt so steif</text>
<text x="220.0" y="304.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">Weg halb so groß, Kraft gleich</text>
<rect x="450" y="8" width="400" height="314" rx="8" fill="none" stroke="#E2E8EC"/>
<text x="650.0" y="36.0" text-anchor="middle" font-size="20" font-weight="700" fill="#022541">Weg vorgegeben</text>
<text x="650.0" y="58.0" text-anchor="middle" font-size="15" fill="#7A858B">Last ist eine Verschiebung</text>
<line x1="480" y1="82" x2="480" y2="142" stroke="#2E3639" stroke-width="3"/>
<line x1="480" y1="82" x2="470" y2="92" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="94" x2="470" y2="104" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="106" x2="470" y2="116" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="118" x2="470" y2="128" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="130" x2="470" y2="140" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="480.0,112.0 492.0,112.0 501.2,99.0 519.7,125.0 538.1,99.0 556.6,125.0 575.0,99.0 593.4,125.0 611.9,99.0 630.3,125.0 648.8,99.0 658.0,112.0 670.0,112.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="670.0" y="94" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M700.0,112.0 L760.0,112.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="730.0" y="100.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">F</text>
<line x1="590" y1="86" x2="590" y2="156" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M593.0,150.0 L667.0,150.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="630.0" y="172.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u</text>
<text x="484.0" y="76.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">Feder</text>
<line x1="480" y1="184" x2="480" y2="244" stroke="#2E3639" stroke-width="3"/>
<line x1="480" y1="184" x2="470" y2="194" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="196" x2="470" y2="206" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="208" x2="470" y2="218" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="220" x2="470" y2="230" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="232" x2="470" y2="242" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="480.0,214.0 492.0,214.0 501.2,201.0 519.7,227.0 538.1,201.0 556.6,227.0 575.0,201.0 593.4,227.0 611.9,201.0 630.3,227.0 648.8,201.0 658.0,214.0 670.0,214.0" fill="none" stroke="#022541" stroke-width="5" stroke-linejoin="round"/>
<rect x="670.0" y="196" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M700.0,214.0 L820.0,214.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="760.0" y="202.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">2 F</text>
<line x1="590" y1="188" x2="590" y2="258" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M593.0,252.0 L667.0,252.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="630.0" y="274.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u</text>
<text x="484.0" y="178.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">doppelt so steif</text>
<text x="650.0" y="304.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">Weg gleich, Kraft doppelt so groß</text>
</g>
</svg>
</figure>
<!-- linear-steifigkeit:ende -->

!!! tip "Erkenntnis: Was ein steiferes Bauteil ändert"
    - Wenn die Last eine Kraft oder ein Druck ist und der E-Modul doppelt so groß, dann ist die Verformung halb so groß. Die Spannung bleibt gleich, solange alle Bauteile denselben Werkstoff haben.
    - Wenn die Last eine vorgegebene Verschiebung ist (`Displacement`), dann bleibt die Verformung gleich, und die Spannung ist doppelt so groß.

</div>

Weiter mit dem ersten Kontakt: [Linearer Kontakt](Kontakt_linear.md).
