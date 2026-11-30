---
icon: material/numeric-6-circle-outline
hide:
  - toc
sektion: Ausblick
title: Stufe 6, Knicken und Beulen
order: 310
kurz: Wann ein Bauteil unter Druck ausweicht und wie man das rechnet
thumb: ../01_Verbindungen/images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-numeric-6-circle-outline: Stufe 6: Knicken und Beulen

Ein schlankes Bauteil unter Druck kann seitlich ausweichen, lange bevor die Spannung die Streckgrenze erreicht. Ein Stab knickt, eine dünne Wand beult. Die statische Rechnung zeigt das nicht: Sie rechnet für jede Last eine Verformung in Richtung der Last.

Das kurze Flanschrohr ist dafür zu gedrungen, es würde fließen, bevor es knickt. Für diese Stufe nehmen Sie deshalb dasselbe Rohrprofil 4 m lang.

!!! bug "ENTWURF: Archiv und Werte fehlen"
    - Das Archiv `Rohr_lang.wbpz` ist noch nicht gebaut, der Lastfaktor aus ANSYS fehlt.
    - Die Handrechnung nach Euler steht unten.

## Gegeben

[:material-paperclip: Rohr_lang.wbpz](assets/Rohr_lang.wbpz)

- Rohr außen 100 mm, Wand 4 mm, Länge 4000 mm, als Linienkörper mit Rohrquerschnitt ([Praktikum 4, Linienstrukturen](../../P4_Abstraktionen/04_Linienstrukturen/Linienstrukturen.md))
- Stahl (`Structural Steel`)
- Beide Enden gelenkig: an einem Ende alle Verschiebungen gesperrt, am anderen nur quer zur Achse, Verdrehung um die Achse an einem Ende gesperrt
- Druckkraft 1000 N in Längsrichtung am verschieblichen Ende

## Handrechnung nach Euler

$$
F_k = \frac{\pi^2 \cdot E \cdot I}{L^2}
$$

- $F_k$: Knickkraft in N
- $E$: Elastizitätsmodul, 200 000 MPa
- $I$: Flächenträgheitsmoment des Rohrs, 1,392 · 10⁶ mm⁴
- $L$: Knicklänge, bei beidseits gelenkiger Lagerung die Stablänge 4000 mm

Ergebnis: $F_k$ = 171,7 kN. Die Spannung dabei ist 142 MPa, also kleiner als die Streckgrenze: Das Rohr knickt, bevor es fließt.

## Rechnen

<div class="steps" markdown="1" data-kategorie="Analyse" data-titel="Knicken und Beulen rechnen (Eigenvalue Buckling)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Statische Rechnung</p>
    <p>Die statische Rechnung mit der Druckkraft lösen, wie bisher.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Beulanalyse anhängen</p>
    <p>In der Workbench-Projektseite <code>Eigenvalue Buckling</code> aus der <code>Toolbox</code> auf die Zeile <code>Solution</code> der statischen Analyse ziehen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Formen festlegen</p>
    <p>Im neuen Zweig <code>Analysis Settings → Max Modes to Find: 3</code>, dann <code>Solve</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Auswerten</p>
    <p><code>Rechtsklick Solution → Insert → Deformation → Total</code> je Form (<code>Mode</code>). Im Detailfenster steht der <code>Load Multiplier</code>.</p>
  </div>

</div>

- Der Lastfaktor (`Load Multiplier`) sagt, mit welchem Faktor die aufgebrachte Last multipliziert werden muss, damit das Bauteil knickt. Lastfaktor mal 1000 N ergibt die Knickkraft.
- Die Verformung zeigt nur die Form, nicht ihre Größe. Die Zahlen auf der Farbskala haben keine Bedeutung.

## Gesucht

### Wie verhält sich der Lastfaktor der ersten Form zur Handrechnung?

<div class="multiple-choice-question" data-correct="A" data-points="5" data-attempts="2" data-hints="Euler gilt für einen idealen, geraden, schlanken Stab. Genau das ist das Modell.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k6_a" name="p5k6">
      <label for="p5k6_a">Fast gleich, etwa 172</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k6_b" name="p5k6">
      <label for="p5k6_b">Deutlich kleiner</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k6_c" name="p5k6">
      <label for="p5k6_c">Deutlich größer</label>
    </div>
  </div>
</div>

### Sie rechnen nur das halbe Rohr mit Symmetrie in der Mitte. Welche Formen fehlen dann?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Die Symmetrie erlaubt nur Formen, die zur Mitte gespiegelt gleich aussehen. Zeichnen Sie die erste und die zweite Form auf.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k6s_a" name="p5k6s">
      <label for="p5k6s_a">Die erste Form, die halbe Sinuswelle</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k6s_b" name="p5k6s">
      <label for="p5k6s_b">Die zweite, vierte und jede weitere Form, die zur Mitte nicht symmetrisch ist</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k6s_c" name="p5k6s">
      <label for="p5k6s_c">Keine, Symmetrie ändert nichts</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Was Stufe 6 zeigt**

- Für einen schlanken Stab trifft die Beulanalyse die Euler-Knickkraft.
- Symmetrie nur, wenn auch die Lösung symmetrisch ist. Hier bleibt die erste Form erhalten, aber Formen, die zur Mitte antisymmetrisch sind, fehlen. Beim Beulen und bei Eigenfrequenzen daher das ganze Modell rechnen oder die Symmetrie bewusst prüfen.

<!-- ENTWURF: Bild der ersten drei Formen und Lastfaktoren aus dem Pool. -->

</div>

## Grenzen der linearen Beulanalyse

- Die Rechnung nimmt ein perfekt gerades Bauteil an. Echte Bauteile sind leicht krumm oder ungleich dick und knicken früher.
- Dünnwandige Schalen wie Rohre mit dünner Wand oder Dosen beulen örtlich. Dort liegt die lineare Beulanalyse oft weit auf der unsicheren Seite: Versuche erreichen je nach Verhältnis von Radius zu Wanddicke oft nur 20 bis 60 % des berechneten Werts.
- Für solche Fälle rechnet man nichtlinear mit einer kleinen Vorverformung (Imperfektion), siehe [Nichtlinearitäten](Nichtlinearitaeten.md).
- Für eine örtlich beulende Wand braucht das Netz mehrere Elemente über die Dicke oder Schalenelemente ([Praktikum 4](../../P4_Abstraktionen/05_Flaechenstrukturen/Flaechenstrukturen.md)).
