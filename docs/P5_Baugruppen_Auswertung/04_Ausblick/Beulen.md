---
icon: material/arrow-collapse-vertical
hide:
  - toc
sektion: Ausblick
title: Zusatz, Knicken und Beulen
order: 310
kurz: Wann ein Bauteil unter Druck ausweicht und wie man das rechnet
thumb: ../01_Verbindungen/images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-arrow-collapse-vertical: Zusatz: Knicken und Beulen

!!! note "Zusatz"
    Dieser Teil ist für alle, die mit „Duktil oder spröde“ fertig sind. Die Lösung unten zeigt das Ergebnis auch ohne eigene Rechnung.

Ein schlankes Bauteil unter Druck kann seitlich ausweichen, lange bevor die Spannung die Streckgrenze erreicht. Ein Stab knickt, eine dünne Wand beult. Die statische Rechnung zeigt das nicht: Sie rechnet für jede Last eine Verformung in Richtung der Last.

Das kurze Flanschrohr ist dafür zu gedrungen, es würde fließen, bevor es knickt. Sie bauen deshalb dasselbe Rohrprofil 4 m lang als Balkenmodell auf. Das geht schnell, die Rechnung dauert etwa 15 Sekunden.

## Gegeben

- Rohr außen 100 mm, Wand 4 mm, Länge 4000 mm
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

Ergebnis: $F_k$ = 171 700 N. Die Spannung dabei ist 142 MPa, also kleiner als die Streckgrenze: Das Rohr knickt, bevor es fließt.

## Modell aufbauen

Die Klickwege für Linienkörper stehen in [Praktikum 4, Umsetzung](../../P4_Abstraktionen/04_Linienstrukturen/Umsetzung.md).

<div class="steps" markdown="1" data-kategorie="Analyse" data-titel="Druckstab als Balkenmodell aufbauen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Linie mit Rohrprofil</p>
    <p>Neues System <code>Static Structural</code>. In SpaceClaim eine Linie von 4000 mm zeichnen und ihr unter <code>Reiter Prepare → Profiles</code> ein Rohrprofil zuweisen. Die Maße folgen in Mechanical.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Querschnitt einstellen</p>
    <p><code>Strukturbaum → Cross Sections</code>, das Rohrprofil auswählen, <code>Detailfenster → Dimensions</code>: Innenradius 46 mm, Außenradius 50 mm. Voreingestellt sind 10 mm und 20 mm.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Netz und Lager</p>
    <p>Netzgröße 100 mm. An einem Endpunkt <code>Displacement</code> 0, 0, 0 und <code>Fixed Rotation</code> nur um die Stabachse, am anderen Endpunkt <code>Displacement</code> quer zur Achse 0, längs frei.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Last und Kontrolle</p>
    <p><code>Force</code> 1000 N als Druck am verschieblichen Ende, lösen. Der Stab muss um 0,0166 mm kürzer werden.</p>
  </div>

</div>

## Knicken rechnen

<div class="steps" markdown="1" data-kategorie="Analyse" data-titel="Knicken und Beulen rechnen (Eigenvalue Buckling)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Beulanalyse anhängen</p>
    <p>In der Workbench-Projektseite <code>Eigenvalue Buckling</code> aus der <code>Toolbox</code> auf die Zeile <code>Solution</code> der statischen Analyse ziehen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Formen festlegen</p>
    <p>Im neuen Zweig <code>Analysis Settings → Max Modes to Find: 6</code>, dann <code>Solve</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Auswerten</p>
    <p><code>Rechtsklick Solution → Insert → Deformation → Total</code> je Form (<code>Mode</code>). Im Detailfenster steht der <code>Load Multiplier</code>.</p>
  </div>

</div>

- Der Lastfaktor (`Load Multiplier`) sagt, mit welchem Faktor die aufgebrachte Last multipliziert werden muss, damit das Bauteil knickt. Lastfaktor mal 1000 N ergibt die Knickkraft.
- Wenn die aufgebrachte Last die echte Betriebslast ist, dann ist der Lastfaktor die Sicherheit gegen Knicken. Unter 1 heißt: Das Bauteil knickt schon vorher.
- Die Verformung zeigt nur die Form, nicht ihre Größe. Die Zahlen auf der Farbskala haben keine Bedeutung.

## Gegenprobe: 200 000 N

Stellen Sie die Druckkraft in der statischen Rechnung auf 200 000 N, also über die Knickkraft, und lösen Sie beide Analysen noch einmal. Sehen Sie sich Verformung und Spannung der statischen Rechnung an (`Beam Section Results: Yes`).

## Gesucht

### Wie verhält sich der Lastfaktor der ersten Form zur Handrechnung?

<div class="multiple-choice-question" data-correct="A" data-points="5" data-attempts="2" data-hints="Euler gilt für einen idealen, geraden, schlanken Stab. Genau das ist das Modell.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k6_a" name="p5k6">
      <label for="p5k6_a">Fast gleich, etwa 171</label>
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

### Was zeigt die statische Rechnung bei 200 000 N?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Eine lineare Rechnung verdoppelt jedes Ergebnis, wenn die Last sich verdoppelt. Kann dabei eine neue Verformungsrichtung entstehen?">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k6s_a" name="p5k6s">
      <label for="p5k6s_a">Das Rohr knickt seitlich aus.</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k6s_b" name="p5k6s">
      <label for="p5k6s_b">Das Rohr bleibt gerade und wird nur kürzer. Erst der Lastfaktor unter 1 zeigt, dass es knickt.</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k6s_c" name="p5k6s">
      <label for="p5k6s_c">Die Rechnung bricht mit einer Fehlermeldung ab.</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Was die Beulanalyse zeigt**

| Form | Lastfaktor bei 1000 N | Knickkraft | Euler | Abweichung |
|---|---|---|---|---|
| 1, eine Halbwelle | 170,8 | 170 800 N | 171 700 N | −0,5 % |
| 2, zwei Halbwellen | 675,6 | 675 600 N | 686 800 N | −1,6 % |
| 3, drei Halbwellen | 1493 | 1493 000 N | 1545 000 N | −3,4 % |

<figure style="text-align:center;">
  <img src="../images/Stufe6_Mode1.png" alt="Erste Knickform: eine Halbwelle, Lastfaktor 170,77" width="600">
  <img src="../images/Stufe6_Mode3.png" alt="Zweite Knickform: zwei Halbwellen, Lastfaktor 675,61" width="600">
  <img src="../images/Stufe6_Mode5.png" alt="Dritte Knickform: drei Halbwellen, Lastfaktor 1493" width="600">
  <figcaption>Die ersten drei Knickformen (Mode 1, 3 und 5), 200-fach überhöht</figcaption>
</figure>

- Für einen schlanken Stab trifft die Beulanalyse die Euler-Knickkraft.
- Jede Form kommt zweimal mit demselben Lastfaktor: Ein rundes Rohr knickt in beide Querrichtungen gleich. Für drei verschiedene Formen braucht es deshalb sechs Modes.
- Die Abweichung zu Euler wächst mit der Zahl der Wellen: Das Balkenelement rechnet die Schubverformung mit, die Formel von Euler nicht.

**Die Gegenprobe**

| Bei 200 000 N | Statische Rechnung | Beulanalyse |
|---|---|---|
| Ergebnis | Stab bleibt gerade, 3,32 mm kürzer, Druckspannung 166 MPa | Lastfaktor 0,854 |
| Aussage | Festigkeit in Ordnung | knickt schon bei 170 800 N |

<figure style="text-align:center;">
  <img src="../images/Stufe6_200kN_Statik.png" alt="Statische Rechnung bei 200 000 N: der Stab bleibt gerade und wird 3,32 mm kürzer" width="600">
  <figcaption>Statische Rechnung bei 200 000 N, 60-fach überhöht: kein Knicken zu sehen</figcaption>
</figure>

- Die lineare statische Rechnung knickt nie, egal wie groß die Last ist: 200-fache Last, 200-fache Stauchung, sonst nichts.
- Die Knickkraft bleibt dieselbe: 0,854 · 200 000 N = 170 800 N. Nur der Lastfaktor ändert sich mit der aufgebrachten Last. Auch die Knickformen sehen genauso aus wie bei 1000 N.
- Ein Festigkeitsnachweis allein reicht bei schlanken Bauteilen unter Druck nicht.

</div>

## Grenzen der linearen Beulanalyse

- Die Rechnung nimmt ein perfekt gerades Bauteil an. Echte Bauteile sind leicht krumm oder ungleich dick und knicken früher.
- Für solche Fälle rechnet man nichtlinear mit einer kleinen Vorverformung (Imperfektion), siehe [Nichtlinearitäten](Nichtlinearitaeten.md).
