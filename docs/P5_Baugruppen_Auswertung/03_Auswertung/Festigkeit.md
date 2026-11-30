---
icon: material/numeric-5-circle-outline
hide:
  - toc
sektion: Ergebnisse prüfen und darstellen
title: Stufe 5, duktil oder spröde
order: 240
kurz: Von Mises oder 1. Hauptspannung: welche Spannung zählt?
thumb: ../01_Verbindungen/images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-numeric-5-circle-outline: Stufe 5: duktil oder spröde

Bisher haben Sie immer die Vergleichsspannung nach von Mises ausgewertet. Die passt zu Stahl. Ein spröder Werkstoff wie Grauguss versagt anders: Er reißt dort, wo die größte Zugspannung herrscht. Jetzt werten Sie das Flanschrohr aus Stufe 3 (4 MPa) für beide Werkstoffe aus.

!!! bug "ENTWURF: Werte fehlen"
    - Im Pool zu prüfen: ob `Gray Cast Iron` in der Bibliothek `General Materials` steht und welche Festigkeiten dort eingetragen sind.
    - Orte und Werte der größten Spannungen kommen aus dem Pool.

## Zwei Arten zu versagen

| Werkstoff | versagt durch | maßgebende Spannung | in Mechanical |
|---|---|---|---|
| duktil (Stahl, Aluminium) | Fließen: Der Werkstoff verformt sich bleibend | Vergleichsspannung nach von Mises | `Equivalent (von-Mises)` |
| spröde (Grauguss, Keramik, Glas) | Trennbruch: Ein Riss geht senkrecht zur größten Zugspannung auf | größte Hauptspannung | `Maximum Principal` |

$$
\sigma_v = \sqrt{\tfrac{1}{2}\left[(\sigma_1-\sigma_2)^2+(\sigma_2-\sigma_3)^2+(\sigma_3-\sigma_1)^2\right]}
$$

- $\sigma_v$: Vergleichsspannung nach von Mises in MPa
- $\sigma_1, \sigma_2, \sigma_3$: Hauptspannungen in MPa, $\sigma_1$ ist die größte

- Von Mises kennt kein Vorzeichen: Druck und Zug zählen gleich.
- Die 1. Hauptspannung unterscheidet: Unter Druck ist sie klein oder negativ.
- Spröde Werkstoffe halten auf Druck viel mehr aus als auf Zug. Grauguss etwa drei- bis viermal so viel.

## Aufgabenstellung

- [ ] Im Modell aus Stufe 3 (4 MPa) `Equivalent (von-Mises)` und `Maximum Principal` für die Halbschalen auswerten. Wo liegt jeweils das Maximum?
- [ ] Unter `Engineering Data` den Werkstoff `Gray Cast Iron` aus `General Materials` hinzufügen und den Halbschalen zuweisen. Die Schraube bleibt Stahl.
- [ ] Neu rechnen und beide Spannungen noch einmal auswerten.
- [ ] Für Grauguss die Sicherheit mit dem `Stress Tool` bestimmen.

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Sicherheit für spröden Werkstoff (Stress Tool)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Stress Tool einfügen</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Stress Tool → Max Tensile Stress</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Grenze wählen</p>
    <p><code>Detailfenster → Stress Limit Type: Tensile Ultimate Per Material</code>, dann <code>Safety Factor</code> auswerten</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Druck mitnehmen</p>
    <p>Wahlweise <code>Theory: Mohr-Coulomb Stress</code>: Es berücksichtigt Zug- und Druckfestigkeit zusammen.</p>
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

**Was Stufe 5 zeigt**

- Je nach Werkstoff liegt die kritische Stelle woanders. Unter dem Kopf herrscht vor allem Druck: groß nach von Mises, klein in der 1. Hauptspannung.
- Für Grauguss zählt die Zugseite, etwa am Übergang vom Flansch zur Rohrwand.
- Am Lochrand und an der Kante der Kontaktfläche wachsen die Spannungen mit feinerem Netz weiter: Singularitäten, nicht bewerten ([Ergebnisse prüfen](Pruefen.md)).

<!-- ENTWURF: Bilder beider Spannungen für Stahl und Grauguss aus dem Pool, mit gleicher Farbskala (Named Legends). -->

</div>
