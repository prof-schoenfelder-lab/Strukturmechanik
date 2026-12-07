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

Welche Spannung Sie auswerten, hängt vom Werkstoff ab. Jetzt werten Sie das Flanschrohr aus „Schraube vorgespannt“ (4 MPa) für Stahl und für Grauguss aus.

## Welche Spannung zählt?

| Werkstoff | Beispiele | Bewertet mit | In Mechanical | Verglichen mit |
|---|---|---|---|---|
| duktil | Stahl, Aluminium, Kupfer | Vergleichsspannung nach von Mises | `Equivalent (von-Mises)` | Streckgrenze |
| spröde | Grauguss, Glas, Keramik, Beton | 1. Hauptspannung, also die Zugspannung | `Maximum Principal` | Zugfestigkeit |

- Von Mises unterscheidet nicht zwischen Zug und Druck.
- Die 1. Hauptspannung schon: Unter Druck ist sie klein oder negativ.

!!! tip "Erkenntnis"
    - Wenn der Werkstoff duktil ist, dann bewerten Sie mit der Vergleichsspannung nach von Mises.
    - Wenn er spröde ist, dann mit der 1. Hauptspannung, also den Zugspannungen.

Mehr dazu im Masterstudium, Spezialisierung Computational Mechanics: Kurs „Bauteilbewertung“ im 3. Semester.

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
| Bohrungsrand an der Fuge | 927 MPa | 960 MPa |

<figure style="text-align:center;">
  <img src="../images/Stufe5_Mises.png" alt="Vergleichsspannung um die Bohrung, Blick auf die Kopfauflage: der Ring unter dem Kopf ist hoch beansprucht" width="440">
  <img src="../images/Stufe5_Hauptspannung.png" alt="1. Hauptspannung an derselben Stelle: der Ring unter dem Kopf ist blau, also Druck, das Maximum liegt in der Bohrung an der Fuge" width="440">
  <figcaption>Dieselbe Stelle, links die Vergleichsspannung, rechts die 1. Hauptspannung</figcaption>
</figure>

- Die Spannungen sind fast dieselben wie mit Stahl (Rohrinnenwand 207 MPa). Geändert hat sich die Bewertung.
- Unter dem Kopf meldet von Mises hohe Werte. Die 1. Hauptspannung ist dort negativ: Es ist Druck, und davon hält Grauguss 820 MPa aus.
- An der Rohrinnenwand ist es Zug: 205 MPa gegen 240 MPa Zugfestigkeit, Sicherheit etwa 1,2. Für Stahl wäre dieselbe Stelle unkritisch.
- Am Bohrungsrand in der Fuge drücken die Flansche aufeinander und biegen sich. Dort liegt die Sicherheit bei 0,25: Ein Flansch aus Grauguss würde von der Bohrung aus reißen.
- Der weichere Flansch ändert auch die Schraubenkraft: 46 200 N statt 45 000 N mit Stahl.

<figure style="text-align:center;">
  <img src="../images/Stufe5_Sicherheit.png" alt="Sicherheit gegen Trennbruch für Grauguss: rot unter 1 rund um die Bohrung auf der Fugenseite, orange zwischen 1 und 5 an Flansch und Rohrinnenwand" width="640">
  <figcaption>Sicherheit nach <code>Max Tensile Stress</code> für Grauguss, Verformung 20-fach überhöht: Rot heißt unter 1</figcaption>
</figure>

</div>
