---
icon: material/screw-machine-flat-top
hide:
  - toc
sektion: Schrauben
title: Schraube anbinden und vorspannen
order: 140
kurz: Schraube vorspannen, dann den Druck aufbringen
thumb: images/Kachel_Vorspannung.excalidraw.png
typ: uebung
---

# :material-screw-machine-flat-top: Schraube anbinden und vorspannen

In der Rechnung „Fuge mit Reibung“ klafft die Fuge, sobald Druck kommt. Eine echte Schraube wird beim Anziehen gedehnt und presst die Flansche zusammen. Die Theorie dazu steht in [Schrauben berechnen](Schraube.md).

## Schraube liegt auf: Kopf und Mutter mit Reibung

Bisher sind Kopf und Mutter auf den Flansch geklebt. In Wirklichkeit liegen sie nur auf.

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Schraube mit Kontakten anbinden">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kopfauflage und Mutterauflage: Reibung</p>
    <p>Im Modell „Fuge mit Reibung“ die Kontakte Kopf an Flansch und Mutter an Flansch auf <code>Frictional</code>, <code>Friction Coefficient: 0,12</code> stellen. Zwischen Schaft und Loch gibt es keinen Kontakt: Der Schaft hat Spiel.</p>
  </div>

</div>

Gerechnet wird erst mit Vorspannung. Ohne sie ändert sich gegenüber „Fuge mit Reibung“ wenig: Schraubenkraft 36 125 N statt 37 273 N.

## Schraube vorgespannt: erst anziehen, dann Druck

!!! info "Neu: Randbedingung `Bolt Pretension` (Schraubenvorspannung)"
    - Sie bringt die Vorspannkraft in die Schraube, wie das Anziehen in der Werkstatt.
    - Sie steht im Strukturbaum unter `Static Structural` wie Lasten und Lager und sitzt auf der Mantelfläche des Schafts.
    - Nach dem Rechnen zeigt ein `Probe` `Bolt Pretension` die Kraft in der Schraube.

### 1. Zwei Lastschritte anlegen

Bisher war die Reihenfolge der Lastschritte egal, jetzt zählt sie: erst anziehen, dann Druck.

| Schritt (`Steps`) | Zeit (`Time`) | Schraubenvorspannung | Innendruck |
|---|---|---|---|
| 1 | 1 | `Load`: anziehen auf 29 600 N | 0 MPa |
| 2 | 2 | `Lock`: Mutter bleibt stehen | 4 MPa |

Die Zeit ist das Ende des Schritts, so steht es auch im Fenster `Tabular Data`. Dort gibt es zusätzlich die Startzeile mit Zeit 0.

So spannt die Schraubenvorspannung vor: Mechanical schneidet den Schaft in der Mitte durch und schiebt die beiden Hälften ein Stück ineinander. Die Schraube wird dadurch kürzer und zieht die Flansche zusammen: Die Vorspannung ist im Modell eine Verkürzung der Schraube.

<!-- vorspannung-schnitt:start -->
<figure style="text-align:center;margin:1em auto">
<svg viewBox="0 0 780 300" width="780" style="max-width:100%;height:auto" role="img" aria-label="Drei Bilder nebeneinander. Erstens: Schraube ohne Kraft zwischen den Flanschen. Zweitens: Mechanical schneidet den Schaft in der Mitte durch. Drittens: Die beiden Hälften werden ineinander geschoben, die Schraube ist kürzer und zieht die Flansche zusammen.">
<defs><marker id="p5ll-c2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5ll-n2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<line x1="260" y1="14" x2="260" y2="290" stroke="#E2E8EC" stroke-width="1.5"/>
<line x1="520" y1="14" x2="520" y2="290" stroke="#E2E8EC" stroke-width="1.5"/>
<rect x="40" y="124.0" width="180" height="36" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/><rect x="40" y="160.0" width="180" height="36" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/><rect x="106" y="110.0" width="48" height="14" rx="2" fill="#004699"/><rect x="106" y="196.0" width="48" height="14" rx="2" fill="#004699"/><rect x="123" y="124.0" width="14" height="72.0" fill="#004699"/>
<text x="130" y="34" text-anchor="middle" font-size="19" font-weight="700" fill="#022541">1. Schraube ohne Kraft</text>
<text x="130" y="58" text-anchor="middle" font-size="16" fill="#2E3639">eingebaut, noch nicht angezogen</text>
<text x="130" y="262" text-anchor="middle" font-size="17" font-weight="600" fill="#004699">Keine Kraft im Schaft</text>
<rect x="300" y="124.0" width="180" height="36" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/><rect x="300" y="160.0" width="180" height="36" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/><rect x="366" y="110.0" width="48" height="14" rx="2" fill="#004699"/><rect x="366" y="196.0" width="48" height="14" rx="2" fill="#004699"/><rect x="383" y="124.0" width="14" height="34.0" fill="#004699"/><rect x="383" y="162.0" width="14" height="34.0" fill="#004699"/>
<text x="390" y="34" text-anchor="middle" font-size="19" font-weight="700" fill="#022541">2. Schnitt im Schaft</text>
<text x="390" y="58" text-anchor="middle" font-size="16" fill="#2E3639">Mechanical trennt den Schaft</text>
<text x="390" y="262" text-anchor="middle" font-size="17" font-weight="600" fill="#004699">Zwei Hälften</text>
<rect x="560" y="124.0" width="180" height="36" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/><rect x="560" y="160.0" width="180" height="36" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/><rect x="626" y="110.0" width="48" height="14" rx="2" fill="#004699"/><rect x="626" y="196.0" width="48" height="14" rx="2" fill="#004699"/><rect x="643" y="124.0" width="14" height="72.0" fill="#004699"/><rect x="643" y="156" width="14" height="8" fill="#022541"/><line x1="674" y1="130" x2="674" y2="154" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-c2)"/><line x1="674" y1="190" x2="674" y2="166" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-c2)"/>
<text x="650" y="34" text-anchor="middle" font-size="19" font-weight="700" fill="#022541">3. Hälften ineinander schieben</text>
<text x="650" y="58" text-anchor="middle" font-size="16" fill="#2E3639">Die Schraube wird kürzer</text>
<text x="650" y="262" text-anchor="middle" font-size="17" font-weight="600" fill="#004699">Zug im Schaft, Druck in der Fuge</text>
<g fill="#7A858B" font-size="16" font-style="italic"><text x="428" y="92">Schnitt</text><path d="M424,94 Q406,110 400,152" fill="none" stroke="#7A858B" stroke-width="1.8" marker-end="url(#p5ll-n2)"/><text x="622" y="80" text-anchor="end">Verkürzung</text><text x="622" y="99" text-anchor="end">0,075 mm</text><path d="M626,90 Q644,110 646,150" fill="none" stroke="#7A858B" stroke-width="1.8" marker-end="url(#p5ll-n2)"/></g>
</g></svg>
<figcaption>Prinzipbild: Die Verkürzung ist stark überhöht. Den wirklichen Wert zeigt Mechanical nach dem Rechnen als Adjustment.</figcaption>
</figure>
<!-- vorspannung-schnitt:ende -->

Für jeden Lastschritt legen Sie fest, was Mechanical im Schnitt festhält. Die beiden Möglichkeiten heißen `Load` und `Lock`:

| | festgehalten | stellt sich ein | in der Werkstatt |
|---|---|---|---|
| `Load` | die Kraft | die Verkürzung | anziehen, bis der Drehmomentschlüssel klickt |
| `Lock` | die Verkürzung | die Kraft | Die Mutter bleibt stehen, der Druck kommt dazu |

<!-- loadlock-schalter:start -->
<figure style="text-align:center;margin:1em auto">
<svg viewBox="0 0 780 330" width="780" style="max-width:100%;height:auto" role="img" aria-label="Drei Bilder nebeneinander. Schritt 1 mit Load: Die Schafthälften werden ineinander geschoben, bis 29 600 N erreicht sind, die Fuge ist zu. Schritt 2 mit Lock: Die Verkürzung ist festgehalten, die Schraubenkraft steigt, die Fuge geht wenig auf. Schritt 2 mit Load: Die Kraft bleibt bei 29 600 N, die Schraube wird länger, die Fuge geht weit auf.">
<defs>
<marker id="p5ll-c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker>
<marker id="p5ll-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker>
</defs><g font-family="Source Sans Pro, sans-serif">
<line x1="260" y1="14" x2="260" y2="320" stroke="#E2E8EC" stroke-width="1.5"/>
<line x1="520" y1="14" x2="520" y2="320" stroke="#E2E8EC" stroke-width="1.5"/>
<rect x="40" y="124.0" width="180" height="36" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/><rect x="40" y="160.0" width="180" height="36" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/><rect x="106" y="110.0" width="48" height="14" rx="2" fill="#004699"/><rect x="106" y="196.0" width="48" height="14" rx="2" fill="#004699"/><rect x="123" y="124.0" width="14" height="34.5" fill="#004699"/><rect x="123" y="161.5" width="14" height="34.5" fill="#004699"/><line x1="154" y1="130" x2="154" y2="154" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-c)"/><line x1="154" y1="190" x2="154" y2="166" stroke="#009EE3" stroke-width="3" marker-end="url(#p5ll-c)"/><text x="130" y="34" text-anchor="middle" font-size="19" font-weight="700" fill="#022541">Schritt 1: Load</text><text x="130" y="58" text-anchor="middle" font-size="16" fill="#2E3639">Schraube kürzen, bis die Kraft stimmt</text><text x="130" y="268" text-anchor="middle" font-size="21" font-weight="700" fill="#004699">29 600 N</text><text x="130" y="292" text-anchor="middle" font-size="16" fill="#2E3639">Fuge zu, noch kein Druck</text>
<rect x="300" y="121.0" width="180" height="36" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/><rect x="300" y="163.0" width="180" height="36" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/><rect x="366" y="107.0" width="48" height="14" rx="2" fill="#004699"/><rect x="366" y="199.0" width="48" height="14" rx="2" fill="#004699"/><rect x="383" y="121.0" width="14" height="78.0" fill="#004699"/><rect x="375" y="154" width="30" height="12" rx="2" fill="#022541"/><text x="390" y="34" text-anchor="middle" font-size="19" font-weight="700" fill="#022541">Schritt 2 mit Lock</text><text x="390" y="58" text-anchor="middle" font-size="16" fill="#2E3639">Verkürzung bleibt</text><text x="390" y="268" text-anchor="middle" font-size="21" font-weight="700" fill="#004699">Kraft steigt</text><text x="390" y="292" text-anchor="middle" font-size="16" fill="#2E3639">Fuge geht wenig auf</text><text x="390" y="313" text-anchor="middle" font-size="16" fill="#2E3639">Die Schraube hält dagegen</text>
<rect x="560" y="115.0" width="180" height="36" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/><rect x="560" y="169.0" width="180" height="36" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/><rect x="626" y="101.0" width="48" height="14" rx="2" fill="#004699"/><rect x="626" y="205.0" width="48" height="14" rx="2" fill="#004699"/><rect x="643" y="115.0" width="14" height="40.0" fill="#004699"/><rect x="643" y="165.0" width="14" height="40.0" fill="#004699"/><line x1="674" y1="157" x2="674" y2="134" stroke="#E53009" stroke-width="3" marker-end="url(#p5ll-r)"/><line x1="674" y1="163" x2="674" y2="186" stroke="#E53009" stroke-width="3" marker-end="url(#p5ll-r)"/><text x="650" y="34" text-anchor="middle" font-size="19" font-weight="700" fill="#022541">Schritt 2 mit Load</text><text x="650" y="58" text-anchor="middle" font-size="16" fill="#2E3639">Kraft bleibt</text><text x="650" y="268" text-anchor="middle" font-size="21" font-weight="700" fill="#E53009">Kraft bleibt</text><text x="650" y="292" text-anchor="middle" font-size="16" fill="#2E3639">Fuge geht weit auf</text><text x="650" y="313" text-anchor="middle" font-size="16" fill="#2E3639">Die Schraube gibt nach</text>
</g></svg>
<figcaption>Schritt 2 jeweils mit 4 MPa Innendruck. Prinzipbild, der Spalt ist stark überhöht.</figcaption>
</figure>
<!-- loadlock-schalter:ende -->

**Warum in Schritt 2 `Lock`?**

<!-- loadlock-feder:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 400" width="860" style="max-width:100%;height:auto" role="img" aria-label="Links Load wie ein Gewicht: Geht die Fuge auf, bleibt die Kraft gleich. Rechts Lock wie eine gespannte Feder: Geht die Fuge auf, wird die Feder weiter gedehnt und die Kraft steigt.">
<defs><marker id="p5lf-pE53009" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker><marker id="p5lf-p009EE3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5lf-p7A858B" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<line x1="430" y1="20" x2="430" y2="380" stroke="#E2E8EC" stroke-width="1.5"/>
<text x="215.0" y="44.0" text-anchor="middle" font-size="20" font-weight="700" fill="#022541">Load: wie ein Gewicht</text>
<text x="215.0" y="68.0" text-anchor="middle" font-size="16" fill="#2E3639">Die Kraft ist vorgegeben</text>
<text x="24.0" y="108.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">angezogen</text>
<rect x="85" y="146" width="150" height="24" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<rect x="85" y="170" width="150" height="24" fill="#DDE3E7" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="135,146 185,146 175,112 145,112" fill="#022541"/>
<rect x="153" y="104" width="14" height="8" rx="2" fill="#022541"/>
<text x="285.0" y="176.0" text-anchor="start" font-size="20" font-weight="700" fill="#022541">Kraft</text>
<text x="24.0" y="220.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">Fuge will aufgehen</text>
<rect x="85" y="274" width="150" height="24" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<rect x="85" y="320" width="150" height="24" fill="#DDE3E7" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="135,274 185,274 175,240 145,240" fill="#022541"/>
<rect x="153" y="232" width="14" height="8" rx="2" fill="#022541"/>
<text x="285.0" y="315.0" text-anchor="start" font-size="20" font-weight="700" fill="#E53009">Kraft bleibt</text>
<text x="645.0" y="44.0" text-anchor="middle" font-size="20" font-weight="700" fill="#022541">Lock: wie eine gespannte Feder</text>
<text x="645.0" y="68.0" text-anchor="middle" font-size="16" fill="#2E3639">Die Länge ist vorgegeben</text>
<text x="454.0" y="108.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">angezogen</text>
<rect x="515" y="146" width="150" height="24" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<rect x="515" y="170" width="150" height="24" fill="#DDE3E7" stroke="#2E3639" stroke-width="1.5"/>
<path d="M505,140 L693,140 M505,200 L693,200" stroke="#022541" stroke-width="3" fill="none"/>
<polyline points="681.0,140.0 672.0,143.8 690.0,151.2 672.0,158.8 690.0,166.2 672.0,173.8 690.0,181.2 672.0,188.8 690.0,196.2 681.0,200.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<text x="715.0" y="176.0" text-anchor="start" font-size="20" font-weight="700" fill="#022541">Kraft</text>
<text x="454.0" y="220.0" text-anchor="start" font-size="16" font-style="italic" fill="#7A858B">Fuge will aufgehen</text>
<rect x="515" y="274" width="150" height="24" fill="#F2F6F9" stroke="#2E3639" stroke-width="1.5"/>
<rect x="515" y="320" width="150" height="24" fill="#DDE3E7" stroke="#2E3639" stroke-width="1.5"/>
<path d="M505,268 L693,268 M505,350 L693,350" stroke="#022541" stroke-width="3" fill="none"/>
<polyline points="681.0,268.0 672.0,273.1 690.0,283.4 672.0,293.6 690.0,303.9 672.0,314.1 690.0,324.4 672.0,334.6 690.0,344.9 681.0,350.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<text x="715.0" y="315.0" text-anchor="start" font-size="20" font-weight="700" fill="#009EE3">Kraft steigt</text>
</g>
</svg>
</figure>
<!-- loadlock-feder:ende -->

- Nach dem Anziehen steht die Mutter fest. Die Schraube ist dann eine gespannte Feder: Wenn die Fuge aufgehen will, dann wird die Feder weiter gedehnt und zieht stärker. Das bildet `Lock` ab.
- Mit `Load` bliebe die Kraft bei 29 600 N, egal wie weit die Fuge aufgeht: wie ein Gewicht, das auf dem Flansch liegt. Die Steifigkeit der Schraube fehlt dann im Modell.
- Dasselbe gilt, wenn man die Vorspannkraft als Kraft auf die Auflageflächen von Kopf und Mutter gibt statt mit `Bolt Pretension`.

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Zwei Lastschritte anlegen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Zahl der Lastschritte auf 2 stellen</p>
    <p><code>Strukturbaum → Analysis Settings</code>, dann <code>Detailfenster → Step Controls → Number Of Steps: 2</code>. Steht dort schon 2, bleibt es so.</p>
  </div>

</div>

- Schritt 1: nur vorspannen
- Schritt 2: Vorspannung sperren und den Innendruck aufbringen

### 2. Schraube vorspannen

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Schraube vorspannen (Bolt Pretension)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Bolt Pretension einfügen</p>
    <p>Der Schaft steckt in den Flanschen und lässt sich so nicht anklicken. Deshalb zuerst die Halbschalen ausblenden: <code>Strukturbaum → Geometry → Schraube</code>, <code>Rechtsklick → Hide All Other Bodies</code>.</p>
    <p>Die Mantelfläche des Schafts auswählen, dann <code>Rechtsklick Strukturbaum Static Structural → Insert → Bolt Pretension</code>.</p>
    <p>Danach wieder alles einblenden: <code>Rechtsklick im Grafikfenster → Show All Bodies</code>.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schritt 1: Vorspannkraft</p>
    <p><code>Detailfenster → Define By: Load</code>, <code>Preload: 29 600 N</code>. Im Viertel steckt eine ganze Schraube, also die ganze Vorspannkraft.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schritt 2: gesperrt</p>
    <p>Mechanical trägt für Schritt 2 unter <code>Define By</code> von selbst <code>Lock</code> ein. Im Fenster <code>Tabular Data</code> steht dann:</p>
    <table style="margin:.5em 0;font-size:.8rem">
      <thead><tr><th>Steps</th><th>Define By</th><th>Preload [N]</th></tr></thead>
      <tbody>
        <tr><td>1</td><td>Load</td><td>29600</td></tr>
        <tr><td>2</td><td>Lock</td><td>N/A</td></tr>
      </tbody>
    </table>
  </div>

</div>

!!! warning "Mechanical warnt: „… recommended to apply the bolt pretension load on the scoped part with body scoping“"
    Die Meldung kommt, weil Kopf und Mutter dicker sind als der Schaft. Sie betrifft Netze, die längs des Schafts grob sind. Hier ist der Schaft 16 mm lang und mit 2 mm vernetzt, die Auswahl über die Mantelfläche bleibt.

    Kontrolle nach dem Rechnen: Wenn die Vorspannung richtig aufgebracht ist, dann steht bei Zeit 1 an der Schraube die Vorspannkraft von 29 600 N.

### 3. Innendruck erst in Schritt 2

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Last erst im zweiten Lastschritt aufbringen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Druck je Lastschritt eintragen</p>
    <p>Den Innendruck auswählen und im Fenster <code>Tabular Data</code> eintragen:</p>
    <table style="margin:.5em 0;font-size:.8rem">
      <thead><tr><th>Steps</th><th>Time [s]</th><th>Pressure [MPa]</th></tr></thead>
      <tbody>
        <tr><td>1</td><td>0</td><td>0</td></tr>
        <tr><td>1</td><td>1</td><td>0</td></tr>
        <tr><td>2</td><td>2</td><td>4</td></tr>
      </tbody>
    </table>
  </div>

</div>

### 4. Lösen und auswerten

`Solve`. Wegen der Reibkontakte ist die Rechnung nichtlinear.

Fünf Größen, die leicht durcheinandergehen:

| Name | Was es ist | In Mechanical | Hier |
|---|---|---|---|
| Vorspannkraft | Kraft in der Schraube nach dem Anziehen | `Preload` | 29 600 N |
| Verkürzung | so weit schiebt Mechanical die Hälften ineinander | `Adjustment` | 0,075 mm |
| Betriebskraft | Kraft aus dem Innendruck je Schraube | Handrechnung | 18 400 N bei 4 MPa |
| Schraubenkraft | ganze Kraft im Schaft, Vorspannung eingeschlossen | `Working Load` | lesen Sie ab |
| Zusatzkraft | Schraubenkraft minus Vorspannkraft | | rechnen Sie aus |

`Working Load` zeigt in Schritt 1 den Wert 0: Dort ist die Kraft vorgegeben und nicht berechnet.

!!! info "Erwartung nach „Schrauben berechnen“"
    Wenn die Fuge zu bleibt, dann kommt nur ein kleiner Teil der Betriebskraft in der Schraube an:

    | Größe | Erwartung |
    |---|---|
    | Schraubenkraft bei 4 MPa | wenig über 29 600 N |
    | Spalt an der Rohrinnenseite | 0 („Fuge mit Reibung“ ohne Vorspannung: 0,49 mm) |

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Schraubenkraft auswerten">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schraubenkraft</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Probe → Bolt Pretension</code>. <code>Working Load</code> zeigt in Schritt 2 die Kraft in der Schraube. In Schritt 1 steht dort 0, das ist kein Fehler: Dort gilt <code>Adjustment</code>.</p>
  </div>

</div>

### Die Schraubenkraft in N bei 4 MPa (Zeit 2)

<div class="numeric-question" data-diagramm="p5vs" data-diagramm-x="4" data-answer="45046" data-tolerance="1500" data-points="5" data-attempts="5" data-hints="Probe Bolt Pretension, Working Load in der Zeile für Zeit 2. Schritt 1 Load mit 29 600 N, Schritt 2 Lock, Druck 0, 0, 4 MPa, alle drei Kontakte Frictional mit 0,12.">
</div>

Erwartet war wenig über 29 600 N. Woher der Unterschied kommt, zeigen der Spalt, der Test in Abschnitt 5 und die Kurve danach.

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Spalt messen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spalt</p>
    <p>Wie bei „Fuge mit Reibung“: Das <code>Contact Tool</code> mit <code>Status</code> und <code>Gap</code>, im <code>Worksheet</code> nur die Trennfuge, zeigt, wo die Fuge aufgeht.</p>
    <p>Für den Spalt an den Eckpunkten: <code>Rechtsklick Strukturbaum Solution → Insert → Deformation → Directional</code> an den beiden Eckpunkten der Fuge an der Rohrinnenseite in der Symmetrieebene quer zum Rohr (z = 0), <code>Orientation: Y Axis</code>. In <code>Tabular Data</code> die Zeile für Zeit 2 ablesen: <code>Maximum</code> ist der obere Punkt, <code>Minimum</code> der untere. Der Spalt ist die Differenz.</p>
  </div>

</div>

<!-- ENTWURF 08.12.2026 (SM-47): Directional Deformation statt Probe. Keine neue Zahlenfrage zum Contact Tool auf dieser Seite: hinter der Spalt-Frage (q1) folgen noch vier Zahlenfragen, eine neue Frage würde deren IDs verschieben. -->
### Der Spalt an den Eckpunkten (z = 0) in mm bei 4 MPa (Zeit 2)

<div class="numeric-question" data-answer="0.47" data-tolerance="0.03" data-points="5" data-attempts="5" data-hints="Directional Deformation an den beiden Eckpunkten der Fuge an der Rohrinnenseite in der Symmetrieebene z = 0, Orientation Y Axis. In Tabular Data die Zeile für Zeit 2 (4 MPa): Maximum minus Minimum." data-diagnose="0,636: Das ist nur der obere Punkt (Maximum). Der Spalt ist Maximum minus Minimum. | 0,169: Das ist nur der untere Punkt (Minimum). Der Spalt ist Maximum minus Minimum.">
</div>

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Spannung an der Rohrinnenwand auswerten">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spannung an der Rohrinnenwand</p>
    <p>Wie bei „Fuge mit Reibung“: <code>Equivalent Stress</code> mit <code>Detailfenster → Scoping Method: Named Selection</code>, <code>Named Selection: P5 Innenflaeche</code>. In <code>Tabular Data</code> die Zeile für Zeit 2 ablesen, Spalte <code>Maximum</code>.</p>
  </div>

</div>

### Die größte Vergleichsspannung an der Rohrinnenwand in MPa bei 4 MPa (Zeit 2)

<div class="numeric-question" data-answer="206.8" data-tolerance="5" data-points="5" data-attempts="5" data-hints="Equivalent Stress mit Scoping Method Named Selection, Auswahl P5 Innenflaeche. Abgelesen wird in Tabular Data die Zeile für Zeit 2 (4 MPa), Spalte Maximum. Zeit 1 ist nur die Vorspannung, noch ohne Druck.">
</div>

<div class="solution-images" markdown="1">

**Einordnen: Spannung an der Rohrinnenwand bei 4 MPa**

| Rechnung | Trennfuge | Spalt innen | Spannung Rohrinnenwand |
|---|---|---|---|
| Ein Stück | ein Körper | 0 | 66,2 MPa |
| Alles verklebt | `Bonded` (Verbund) | 0 | 66,3 MPa |
| Fuge mit Reibung | `Frictional` (Reibung), 0,12 | 0,49 mm | 215 MPa |
| **Schraube vorgespannt** | **`Frictional` (Reibung), 0,12, vorgespannt** | **0,47 mm** | **207 MPa** |

- Wenn die Fuge aufgeht, dann biegt sich die Rohrwand auf: gut dreimal so viel Spannung wie im Rohr aus einem Stück.
- Die Vorspannung senkt sie nur um 4 %, weil die Fuge trotzdem aufgeht.

</div>

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Druck in der Trennfuge ansehen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Druck in der Trennfuge</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Contact Tool</code>, in seiner Tabelle (<code>Worksheet</code>) nur den Kontakt der Fuge angehakt lassen, dann <code>Pressure</code> einfügen. Unter <code>Detailfenster → Display Time</code> zwischen Schritt 1 und Schritt 2 wechseln.</p>
  </div>

</div>

### 5. Der Test: Druck verdoppeln

Derselbe Test wie bei „Ein Stück“ und „Fuge mit Reibung“: Was passiert mit der Schraubenkraft, wenn der Druck von 4 auf 8 MPa steigt? Schätzen Sie erst, dann rechnen Sie.

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Dritten Lastschritt mit doppeltem Druck anlegen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Dritten Lastschritt anlegen</p>
    <p><code>Strukturbaum → Analysis Settings</code>, dann <code>Detailfenster → Step Controls → Number Of Steps: 3</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Druck in Schritt 3</p>
    <p>Den Innendruck auswählen, im Fenster <code>Tabular Data</code>: Zeit 3 = 8 MPa. Zeit 2 bleibt bei 4 MPa.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Vorspannung in Schritt 3</p>
    <p>Die <code>Bolt Pretension</code> auswählen: In Schritt 3 muss unter <code>Define By</code> wieder <code>Lock</code> stehen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Rechnen und ablesen</p>
    <p><code>Solve</code>, dann im Probe <code>Bolt Pretension</code> den Wert <code>Working Load</code> bei Zeit 3 ablesen. Zeit 2 zeigt weiter den Wert von oben.</p>
  </div>

</div>

Die folgenden Seiten lesen weiter bei Zeit 2 (4 MPa) ab, der dritte Schritt stört dort nicht.

<div class="wd-reihe" markdown="1">
<div class="wd-links" markdown="1">

### Die Schraubenkraft in N bei 8 MPa (Zeit 3)

<div class="numeric-question" data-diagramm="p5vs" data-diagramm-x="8" data-answer="79326" data-tolerance="2400" data-points="5" data-attempts="5" data-hints="Probe Bolt Pretension, Working Load in der Zeile für Zeit 3. In Schritt 3 steht die Vorspannung auf Lock und der Druck auf 8 MPa.">
</div>

</div>
<div class="wertediagramm" data-diagramm="p5vs" data-fest="0:29600" data-x-titel="Innendruck in MPa" data-y-titel="Schraubenkraft in N" data-x-max="10" data-y-max="100000" data-frage="Wo landet der Punkt|bei 8 MPa?" data-gerade="wenn es gerade|weiterginge" data-erkenntnis="Keine Gerade:|Der Punkt liegt darüber"></div>
</div>

Die ganze Kurve von 0 bis 8 MPa, mit dem Druck in acht Teilschritten gerechnet:

<!-- schraubenkraft-diagramm:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 430" width="860" style="max-width:100%;height:auto" role="img" aria-label="Schraubenkraft über dem Innendruck. Vorgespannt: bis 1 MPa 29 600 N, dann immer steiler, bei 8 MPa 79 326 N. Ohne Vorspannung: Gerade durch den Ursprung, 74 547 N bei 8 MPa. Erwartung, wenn die Fuge zu bleibt: flache Gerade von 29 600 auf 35 856 N.">
<defs><marker id="p5sk-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="15" fill="#2E3639">
<line x1="96.0" y1="344.0" x2="96.0" y2="24" stroke="#E2E8EC"/>
<text x="96.0" y="364.0" text-anchor="middle">0</text>
<line x1="160.2" y1="344.0" x2="160.2" y2="24" stroke="#E2E8EC"/>
<text x="160.2" y="364.0" text-anchor="middle">1</text>
<line x1="224.5" y1="344.0" x2="224.5" y2="24" stroke="#E2E8EC"/>
<text x="224.5" y="364.0" text-anchor="middle">2</text>
<line x1="288.8" y1="344.0" x2="288.8" y2="24" stroke="#E2E8EC"/>
<text x="288.8" y="364.0" text-anchor="middle">3</text>
<line x1="353.0" y1="344.0" x2="353.0" y2="24" stroke="#E2E8EC"/>
<text x="353.0" y="364.0" text-anchor="middle">4</text>
<line x1="417.2" y1="344.0" x2="417.2" y2="24" stroke="#E2E8EC"/>
<text x="417.2" y="364.0" text-anchor="middle">5</text>
<line x1="481.5" y1="344.0" x2="481.5" y2="24" stroke="#E2E8EC"/>
<text x="481.5" y="364.0" text-anchor="middle">6</text>
<line x1="545.8" y1="344.0" x2="545.8" y2="24" stroke="#E2E8EC"/>
<text x="545.8" y="364.0" text-anchor="middle">7</text>
<line x1="610.0" y1="344.0" x2="610.0" y2="24" stroke="#E2E8EC"/>
<text x="610.0" y="364.0" text-anchor="middle">8</text>
<line x1="96" y1="344.0" x2="610.0" y2="344.0" stroke="#E2E8EC"/>
<text x="88" y="349.0" text-anchor="end">0</text>
<line x1="96" y1="264.0" x2="610.0" y2="264.0" stroke="#E2E8EC"/>
<text x="88" y="269.0" text-anchor="end">20 000</text>
<line x1="96" y1="184.0" x2="610.0" y2="184.0" stroke="#E2E8EC"/>
<text x="88" y="189.0" text-anchor="end">40 000</text>
<line x1="96" y1="104.0" x2="610.0" y2="104.0" stroke="#E2E8EC"/>
<text x="88" y="109.0" text-anchor="end">60 000</text>
<line x1="96" y1="24.0" x2="610.0" y2="24.0" stroke="#E2E8EC"/>
<text x="88" y="29.0" text-anchor="end">80 000</text>
<path d="M96,24 V344.0 H610.0" fill="none" stroke="#2E3639" stroke-width="1.5"/>
<text x="353.0" y="388.0" text-anchor="middle" font-weight="600" fill="#022541">Innendruck in MPa</text>
<text x="22" y="184.0" text-anchor="middle" font-weight="600" fill="#022541" transform="rotate(-90 22 184.0)">Schraubenkraft in N</text>
<line x1="96.0" y1="225.6" x2="610.0" y2="200.6" stroke="#022541" stroke-width="2" stroke-dasharray="7 5"/>
<polyline points="96.0,344.0 160.2,306.7 224.5,269.5 288.8,232.2 353.0,194.9 417.2,157.6 481.5,120.4 545.8,83.1 610.0,45.8" fill="none" stroke="#004699" stroke-width="2.5"/>
<polyline points="96.0,225.6 160.2,225.2 224.5,216.9 288.8,194.4 353.0,163.9 417.2,131.0 481.5,96.6 545.8,61.8 610.0,26.7" fill="none" stroke="#009EE3" stroke-width="3"/>
<circle cx="96.0" cy="225.6" r="5" fill="#009EE3"/>
<circle cx="160.2" cy="225.2" r="5" fill="#009EE3"/>
<circle cx="224.5" cy="216.9" r="5" fill="#009EE3"/>
<circle cx="288.8" cy="194.4" r="5" fill="#009EE3"/>
<circle cx="353.0" cy="163.9" r="5" fill="#009EE3"/>
<circle cx="417.2" cy="131.0" r="5" fill="#009EE3"/>
<circle cx="481.5" cy="96.6" r="5" fill="#009EE3"/>
<circle cx="545.8" cy="61.8" r="5" fill="#009EE3"/>
<circle cx="610.0" cy="26.7" r="5" fill="#009EE3"/>
<text x="104.0" y="215.6" font-weight="700" fill="#009EE3">29 600</text>
<text x="498.0" y="34.8" font-weight="700" fill="#009EE3">79 326</text>
<text x="626.0" y="30.8" font-weight="700" fill="#009EE3">vorgespannt</text>
<text x="626.0" y="68.0" font-weight="700" fill="#004699">ohne Vorspannung</text>
<text x="626.0" y="86.0" font-size="14" fill="#004699">(Fuge mit Reibung)</text>
<text x="626.0" y="198.4" font-weight="700" fill="#022541">Erwartung</text>
<text x="626.0" y="216.4" font-size="14" fill="#022541">(Fuge bleibt zu)</text>
<g fill="#7A858B" font-size="16" font-style="italic"><text x="100" y="56">Bis 1 MPa bleibt die Kraft</text><text x="100" y="75">bei der Vorspannkraft</text><path d="M150,84 Q150,150 156.2,215.6" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sk-pn)"/></g>
<g fill="#7A858B" font-size="16" font-style="italic"><text x="300" y="300">Fuge innen weit offen: Die Kraft</text><text x="300" y="319">steigt wie ohne Vorspannung</text><path d="M420,282 Q440,250 479.5,108.4" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sk-pn)"/></g>
<text x="96" y="408" font-size="12" fill="#7A858B">FE-Rechnung: Schraube vorgespannt und Fuge mit Reibung (Kopf und Mutter Bonded),</text>
<text x="96" y="423" font-size="12" fill="#7A858B">8 MPa in 8 Teilschritten, Prüflauf 3 im Pool, 04.12.2026 · P5_Schraubenkraft_Diagramm.py</text>
</g>
</svg>
</figure>
<!-- schraubenkraft-diagramm:ende -->

- **Die Regel stimmt am Anfang:** Bis etwa 1 MPa bleibt die Schraubenkraft fast bei der Vorspannkraft (29 690 N bei 1 MPa). Die Schraube bekommt wenig ab, wie in [Schrauben berechnen](Schraube.md#warum-die-schraube-so-wenig-abbekommt).
- **Danach gilt sie nicht mehr:** Die Fuge geht von der Rohrseite her auf, und die Schraube trägt immer mehr von der Betriebskraft.

!!! tip "Erkenntnis: So sieht nichtlinear aus"
    - Wenn sich mit der Last ändert, wo die Fuge trägt, dann ändert sich die Steifigkeit, und die Kurve knickt: Die Fuge geht von der Rohrseite her immer weiter auf, und die Schraubenkraft steigt immer steiler.
    - Der Test zeigt es: Von 0 auf 4 MPa steigt die Schraubenkraft um 15 446 N, von 4 auf 8 MPa um 34 280 N. Doppelte Last heißt hier nicht doppeltes Ergebnis.
    - Wenn eine Rechnung nichtlinear ist, dann lässt sich nicht von einer Last auf eine andere umrechnen: Jede Last muss gerechnet werden.
    - Ohne Vorspannung ist die Fuge von Anfang an offen. Die Rechnung ist auch dort nichtlinear, das Ergebnis wächst aber gleichmäßig mit der Last.
    - Die Erwartung aus „Schrauben berechnen“ trifft nur den Anfang: Sie kennt den Hebel am Flansch nicht.

### 6. Hält die Schraube?

Zum Schluss wird die Schraube bewertet: aus der Kraft die Spannung im Schaft, dann die Sicherheit gegen die Dehngrenze.

$$
\sigma = \frac{F_S}{A_s} \qquad S = \frac{R_{p0{,}2}}{\sigma}
$$

- $\sigma$: Spannung im Schaft in MPa
- $F_S$: Schraubenkraft in N, `Working Load` bei Zeit 2
- $A_s$: Spannungsquerschnitt in mm². Für die Schraube M10 ist $A_s = 58\ \text{mm}^2$ (Tabelle in [Schrauben berechnen](Schraube.md)).
- $S$: Sicherheit gegen Fließen, ohne Einheit
- $R_{p0{,}2}$: Dehngrenze in MPa, bei Festigkeitsklasse 8.8 sind es 640 MPa

Vereinfacht: nur die Längskraft, ohne Biegung im Schaft und ohne Torsion aus dem Anziehen.

### Die Spannung im Schaft in MPa bei 4 MPa (Zeit 2)

<div class="numeric-question" data-answer="777" data-tolerance="26" data-points="5" data-attempts="5" data-hints="Schraubenkraft bei Zeit 2 durch den Spannungsquerschnitt 58 mm². N je mm² ist dasselbe wie MPa.">
</div>

### Die Sicherheit der Schraube gegen Fließen bei 4 MPa

<div class="numeric-question" data-answer="0.82" data-tolerance="0.03" data-points="5" data-attempts="5" data-hints="Dehngrenze 640 MPa geteilt durch die Spannung im Schaft aus der Frage davor.">
</div>

<div class="solution-images" markdown="1">

**Bewertung der Schraube**

| Zustand | Schraubenkraft | Spannung im Schaft | Sicherheit |
|---|---|---|---|
| nur Vorspannung (Zeit 1) | 29 600 N | 510 MPa | 1,25 |
| **4 MPa (Zeit 2)** | **45 046 N** | **777 MPa** | **0,82** |

- Schon die Vorspannung allein nutzt 80 % der Dehngrenze. Für die Betriebskraft bleibt wenig Reserve.
- Bei 4 MPa liegt die Sicherheit unter 1: Die Schraube fließt, so hält die Verbindung nicht.

!!! tip "Erkenntnis"
    Wenn die Fuge aufgeht, dann bekommt die Schraube fast die ganze Betriebskraft zusätzlich zur Vorspannung. Dafür ist sie nicht ausgelegt.

</div>

## Verständnis

### Wie viel der Betriebskraft kommt bei 4 MPa in der vorgespannten Schraube an?

<div class="multiple-choice-question" data-correct="C" data-points="5" data-attempts="2" data-hints="Vergleichen Sie Working Load in Schritt 2 mit der Vorspannkraft und der Betriebskraft von 18 400 N.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5s1_a" name="p5s1">
      <label for="p5s1_a">Nichts, die Schraubenkraft bleibt bei 29 600 N</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5s1_b" name="p5s1">
      <label for="p5s1_b">Ein kleiner Teil, wie in „Schrauben berechnen“</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5s1_c" name="p5s1">
      <label for="p5s1_c">Der größte Teil, viel mehr als nach „Schrauben berechnen“ erwartet</label>
    </div>
  </div>
</div>

### Was passiert, wenn in Schritt 2 `Load` statt `Lock` steht?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Load hält die Kraft in der Schraube fest, Lock die Dehnung.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5s2_a" name="p5s2">
      <label for="p5s2_a">Die Vorspannung geht verloren</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5s2_b" name="p5s2">
      <label for="p5s2_b">Die Schraubenkraft bleibt bei 29 600 N, die Zusatzkraft aus dem Betrieb erscheint nicht</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5s2_c" name="p5s2">
      <label for="p5s2_c">Die Rechnung bricht ab</label>
    </div>
  </div>
</div>

### Wie sieht die Schraubenkraft über dem Druck von 0 bis 4 MPa aus?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Solange die Fuge zu ist, teilen sich Schraube und Flansch die Last. Was ändert sich, wenn sie innen aufgeht?">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5s3_a" name="p5s3">
      <label for="p5s3_a">Eine Gerade vom Anfang bis zum Ende</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5s3_b" name="p5s3">
      <label for="p5s3_b">Erst flach, dann immer steiler: Die Fuge geht von innen her auf</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5s3_c" name="p5s3">
      <label for="p5s3_c">Erst steil, dann flach</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Was die vorgespannte Schraube zeigt**

<!-- vorspannung-kippen:start -->
<div class="sg p5vk">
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
.p5vk{max-width:860px}
#p5vk-p0:checked~.sg-schalter label[for=p5vk-p0]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5vk-p1:checked~.sg-schalter label[for=p5vk-p1]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5vk-p4:checked~.sg-schalter label[for=p5vk-p4]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5vk-p4:focus-visible~.sg-schalter label[for=p5vk-p4]{outline:2px solid #009EE3}
#p5vk-p0:checked~.sg-schalter .p5vk-h0{visibility:visible}
#p5vk-p0:checked~.sg-schalter label[for=p5vk-p1]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
#p5vk-p1:checked~.sg-schalter .p5vk-h1{visibility:visible}
#p5vk-p1:checked~.sg-schalter label[for=p5vk-p4]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
.p5vk .p5vk-p0{display:none}
#p5vk-p0:checked~svg .p5vk-p0,#p5vk-p0:checked~.sg-text .p5vk-p0{display:inline}
.p5vk .p5vk-p1{display:none}
#p5vk-p1:checked~svg .p5vk-p1,#p5vk-p1:checked~.sg-text .p5vk-p1{display:inline}
.p5vk .p5vk-p4{display:none}
#p5vk-p4:checked~svg .p5vk-p4,#p5vk-p4:checked~.sg-text .p5vk-p4{display:inline}
</style>
<input type="radio" name="p5vk-p0" id="p5vk-p0" checked>
<input type="radio" name="p5vk-p0" id="p5vk-p1">
<input type="radio" name="p5vk-p0" id="p5vk-p4">
<div class="sg-schalter">
<span class="sg-gruppe"><span class="sg-gtitel">Innendruck</span><label for="p5vk-p0">0 MPa</label><label for="p5vk-p1"><span class="sg-los l p5vk-h0">Zum Ausprobieren hier klicken<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span>1 MPa</label><label for="p5vk-p4"><span class="sg-los r p5vk-h1"><svg viewBox="0 0 34 30" width="34" height="30" style="transform:scaleX(-1)"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg>Jetzt 4 MPa</span>4 MPa</label></span>
</div>
<svg class="sg-bild" viewBox="0 0 860 380" width="860" role="img" aria-label="Schnitt durch Rohrwand und Flansch mit vorgespannter Schraube, daneben ein Balken für die Kraft in der Schraube. 0 MPa: Fuge zu, Schraubenkraft 29 600 N. 1 MPa: Schraubenkraft 29 690 N, die Fuge geht innen schon 0,08 mm auf. 4 MPa: Der Flansch kippt um die Zone außen neben der Bohrung, nur dort drückt die Fuge, innen 0,47 mm Spalt, Rohrwand 207 statt 66 MPa. Die Schraubenkraft steigt auf 45 046 N, über die Dehngrenze von 37 120 N.">
<defs><marker id="p5vk-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5vk-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g class="p5vk-p0">
<polygon points="176.0,60.0 204.0,60.0 204.0,150.0 338.0,150.0 450.0,150.0 450.0,190.0 338.0,190.0 176.0,190.0" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="298.0,150.0 354.0,150.0 354.0,132.0 298.0,132.0" fill="#004699"/>
</g>
<g class="p5vk-p0">
<polygon points="176.0,320.0 204.0,320.0 204.0,230.0 338.0,230.0 450.0,230.0 450.0,190.0 338.0,190.0 176.0,190.0" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="298.0,230.0 354.0,230.0 354.0,248.0 298.0,248.0" fill="#004699"/>
</g>
<g class="p5vk-p1">
<polygon points="177.1,58.6 205.1,58.8 204.4,148.8 338.0,150.0 450.0,150.0 450.0,190.0 338.0,190.0 176.0,188.6" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="298.4,149.7 354.0,150.0 354.0,132.0 298.5,131.7" fill="#004699"/>
<line x1="191.2" y1="52.7" x2="191.5" y2="16.7" stroke="#E53009" stroke-width="3" marker-end="url(#p5vk-pr)"/>
<text x="216" y="40" fill="#E53009" font-size="17" font-weight="600">Betriebskraft 4600 N</text>
</g>
<g class="p5vk-p1">
<polygon points="177.1,321.4 205.1,321.2 204.4,231.2 338.0,230.0 450.0,230.0 450.0,190.0 338.0,190.0 176.0,191.4" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="298.4,230.3 354.0,230.0 354.0,248.0 298.5,248.3" fill="#004699"/>
<line x1="191.2" y1="327.3" x2="191.5" y2="363.3" stroke="#E53009" stroke-width="3" marker-end="url(#p5vk-pr)"/>
</g>
<g class="p5vk-p4">
<polygon points="183.0,51.7 211.0,53.2 206.3,143.0 338.0,150.0 450.0,150.0 450.0,190.0 338.0,190.0 176.2,181.5" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="300.1,148.0 354.0,150.0 354.0,132.0 301.1,130.0" fill="#004699"/>
<line x1="197.3" y1="46.4" x2="199.2" y2="10.5" stroke="#E53009" stroke-width="3" marker-end="url(#p5vk-pr)"/>
<text x="216" y="40" fill="#E53009" font-size="17" font-weight="600">Betriebskraft 18 400 N</text>
</g>
<g class="p5vk-p4">
<polygon points="183.0,328.3 211.0,326.8 206.3,237.0 338.0,230.0 450.0,230.0 450.0,190.0 338.0,190.0 176.2,198.5" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<polygon points="300.1,232.0 354.0,230.0 354.0,248.0 301.1,250.0" fill="#004699"/>
<line x1="197.3" y1="333.6" x2="199.2" y2="369.5" stroke="#E53009" stroke-width="3" marker-end="url(#p5vk-pr)"/>
</g>
<rect x="318" y="142" width="16" height="96" fill="#004699"/>
<g class="p5vk-p4"><line x1="338" y1="190" x2="447" y2="190" stroke="#009EE3" stroke-width="6" stroke-linecap="round"/></g>
<g class="p5vk-p0" fill="#7A858B" font-size="16" font-style="italic"><text x="60" y="196" text-anchor="start">Fuge zu</text><path d="M112,190 Q140,190 172,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vk-pn)"/></g>
<g class="p5vk-p1" fill="#7A858B" font-size="16" font-style="italic"><text x="8" y="196" text-anchor="start">Fuge geht innen</text><text x="8" y="215" text-anchor="start">schon auf: 0,08 mm</text><path d="M146,190 Q160,190 172,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vk-pn)"/></g>
<g class="p5vk-p4" fill="#7A858B" font-size="16" font-style="italic"><text x="30" y="196" text-anchor="start">Fuge geht innen</text><text x="30" y="215" text-anchor="start">auf: 0,47 mm</text><path d="M128,190 Q150,190 172,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vk-pn)"/></g>
<g class="p5vk-p4" fill="#7A858B" font-size="16" font-style="italic"><text x="60" y="92" text-anchor="start">Rohrwand:</text><text x="60" y="111" text-anchor="start">207 MPa</text><text x="60" y="130" text-anchor="start">statt 66 MPa</text><path d="M118,136 Q150,150 170,150" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vk-pn)"/></g>
<g class="p5vk-p4" fill="#7A858B" font-size="16" font-style="italic"><text x="468" y="116" text-anchor="start">Flansch kippt um</text><text x="468" y="135" text-anchor="start">die Zone außen</text><text x="468" y="154" text-anchor="start">neben der Bohrung</text><path d="M500,178 Q480,188 368,186" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5vk-pn)"/></g>
<text class="p5vk-p4" x="346" y="216" fill="#009EE3" font-size="16" font-weight="600">nur hier Druck</text>
<line x1="614" y1="330" x2="736" y2="330" stroke="#2E3639" stroke-width="1.5"/>
<rect x="640" y="176.1" width="70" height="153.9" fill="#004699"/>
<text class="p5vk-p0" x="675" y="198.1" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">29 600 N</text>
<text class="p5vk-p1" x="675" y="197.6" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">29 690 N</text>
<rect class="p5vk-p4" x="640" y="95.8" width="70" height="80.3" fill="#E53009"/>
<text class="p5vk-p4" x="675" y="117.8" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">45 046 N</text>
<text class="p5vk-p4" x="675" y="159.8" text-anchor="middle" font-size="15" fill="#fff">+ 15 446 N</text>
<line x1="614" y1="176.1" x2="736" y2="176.1" stroke="#004699" stroke-width="2"/>
<text x="742" y="174.1" font-size="15" fill="#004699" font-weight="600">Vorspannkraft</text>
<text x="742" y="191.1" font-size="15" fill="#004699">29 600 N</text>
<line x1="614" y1="137.0" x2="736" y2="137.0" stroke="#022541" stroke-width="2" stroke-dasharray="6 5"/>
<text x="742" y="135.0" font-size="15" fill="#022541" font-weight="600">Dehngrenze</text>
<text x="742" y="152.0" font-size="15" fill="#022541">37 120 N</text>
<line x1="614" y1="80.4" x2="736" y2="80.4" stroke="#7A858B" stroke-width="2" stroke-dasharray="3 4"/>
<text x="742" y="78.4" font-size="15" fill="#7A858B" font-weight="600">Vorspannkraft +</text>
<text x="742" y="95.4" font-size="15" fill="#7A858B" font-weight="600">Betriebskraft</text>
<text x="742" y="112.4" font-size="15" fill="#7A858B">48 000 N</text>
<text x="675" y="350" text-anchor="middle" font-size="16" font-weight="600" fill="#004699">Kraft in der</text>
<text x="675" y="368" text-anchor="middle" font-size="16" font-weight="600" fill="#004699">Schraube</text>
</g>
</svg>
<p class="sg-text">
<span class="p5vk-p0"><strong>Nur Vorspannung:</strong> Die Schraube zieht die Flansche mit 29 600 N zusammen.</span>
<span class="p5vk-p1"><strong>1 MPa:</strong> Die Schraubenkraft bleibt fast gleich, wie erwartet. Innen geht die Fuge aber schon auf.</span>
<span class="p5vk-p4"><strong>4 MPa:</strong> Von 18 400 N Betriebskraft kommen 15 446 N in der Schraube an, also fast alles. Sie trägt mehr, als die Dehngrenze erlaubt.</span>
</p>
</div>
<!-- vorspannung-kippen:ende -->

- Wenn die Last neben der Schraube angreift, dann kippt der Flansch, und die Fuge geht trotz Vorspannung auf. Das Verspannungsschaubild aus [Schrauben berechnen](Schraube.md#warum-die-schraube-so-wenig-abbekommt) gilt nur für eine Last in der Schraubenachse.
- Die Dehngrenze im Balken rechts: 640 MPa mal 58 mm² sind 37 120 N. Die Bewertung steht in [Hält die Schraube?](#6-halt-die-schraube).
- Daraus folgt die Regel: Eine Schraubenverbindung wird so ausgelegt, dass die Fuge im Betrieb nicht klafft.

<figure style="text-align:center;">
  <img src="../images/Stufe3_Seite.png" alt="Flanschrohr von der Seite, Verformung 20-fach überhöht: der Flansch kippt, die Fuge ist an der Rohrseite offen und außen geschlossen" width="440">
  <img src="../images/Stufe3_Kontaktdruck.png" alt="Druck in der Trennfuge bei 4 MPa: Druck nur außen neben der Bohrung, zwischen Bohrung und Rohrwand null" width="440">
  <figcaption>Links die Verformung 20-fach überhöht, rechts der Druck in der Fuge bei 4 MPa: Die Flansche tragen nur außen neben der Bohrung (Bilder vom Modell aus „Duktil oder spröde“)</figcaption>
</figure>

**Ein typischer Fehler und woran man ihn erkennt**

| Fehler | Was man sieht |
|---|---|
| in Schritt 2 `Load` statt `Lock` | Die Schraubenkraft bleibt genau bei 29 600 N, der Spalt wächst auf 1,4 mm statt 0,47 mm |

</div>
