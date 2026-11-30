---
hide:
 - toc
---

# Zweiseitig gelagerter Balken mit Flächenlast

Wir rechnen nun das eben betrachtete Beispiel:

<figure style="text-align:center;">
  <img src="../images/Uebung01.excalidraw.png" alt="Uebung 1" width="400" class="no-lightbox">
</figure>

## Gegeben

### Material

Stahl

- Elastizitätsmodul: \(E = 210\,\mathrm{GPa}\)
- Querkontraktionszahl: \(\nu = 0{,}3\)

### Geometrie

Balken mit rechteckigem Querschnitt

- Länge \(L = 1000\,\mathrm{mm}\)
- Breite \(b = 30\,\mathrm{mm}\)
- Höhe \(h = 30\,\mathrm{mm}\)

### Vernetzung

- Netzgröße global: \(15\,\mathrm{mm}\)

### Randbedingungen

**Lagerung:**

- entsprechend Skizze

**Belastung:**

- Gleichmäßig verteilte Belastung mit einer resultierenden Kraft  
  \(F = 1000\,\mathrm{N}\) über die gesamte Balkenlänge  
  (entspricht einer Streckenlast \(q_0 = 1\,\mathrm{N/mm}\)).

!!! danger "Wird die Kraftangriffsfläche geteilt, muss auch die Kraft geteilt werden"

    Im reduzierten Modell ist nur ein Teil der belasteten Fläche vorhanden, also darf auch nur der passende Teil der Kraft angreifen: im Halbmodell F/2, im Viertelmodell F/4. Drücke (in MPa) sind schon flächenbezogen und bleiben gleich.

## Aufgabenstellung

!!! abstract "Alle möglichen Symmetrien ausnutzen und die unten gefragten Spannungen und Verschiebungen berechnen."

### Symmetrie

Welche Symmetrieebenen sind im Bauteil möglich?  Das Koordinatensystem liegt genau im Schwerpunkt des Bauteils.

Daran denken:

Um eine Symmetrie zu verwenden, müssen bei der Spiegelung um diese Symmetrieebene folgende Komponenten identisch zum Vollmodell bleiben:

- Geometrie  
- Lasten  
- Lagerung  

<figure style="text-align:center;">
  <img src="../images/SymmetrieBsp_FrageSymmetrie.excalidraw.png" alt="Frage Symmetrieebenen" width="600" class="no-lightbox">
</figure>

<div class="multiple-choice-question" data-correct="B,C" data-points="5" data-attempts="2">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="q1a" name="q1">
      <label for="q1a">x-y Ebene</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="q1b" name="q1">
      <label for="q1b">y-z Ebene</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="q1c" name="q1">
      <label for="q1c">x-z Ebene</label>
    </div>
  </div>
</div>

## Hinweise


??? tip "<code>HINWEIS</code>: Geometrie (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/01_Symmetrie/Umsetzung.md:Geometrie"

??? tip "<code>HINWEIS</code>: Symmetrie (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/01_Symmetrie/Umsetzung.md:Symmetrie"

??? tip "<code>HINWEIS</code>: Darstellung als Vollmodell (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/01_Symmetrie/Umsetzung.md:Darstellung"


## Gesucht

Die folgenden Größen berechnen:

### Die maximale Durchbiegung im Bauteil \(u_\text{max}\) in mm

<div class="numeric-question" data-answer="0.921" data-tolerance="0.03" data-points="5" data-attempts="5"  data-hints="Kraft durch 4 geteilt? Material auf 210 GPa gestellt und Netzgröße 15 mm? Symmetrieeinstellungen richtig übernommen?" data-diagnose="0.967: Dieser Wert entsteht mit dem Standardmaterial Structural Steel (E = 200 GPa) statt des vorgegebenen Stahls (E = 210 GPa). Ist das vorgegebene Material angelegt und dem Körper zugeordnet? | 0.0243: Dieser Wert entsteht, wenn die Schnittfläche fest eingespannt ist (Fixed Support) statt mit Symmetrie gelagert. Die Symmetrie hält die Schnittfläche nur senkrecht zu ihr. | 0.1843: Dieser Wert entsteht, wenn das Balkenende ganz eingespannt ist (Fixed Support auf der Stirnfläche). Laut Skizze ist es nur auf der unteren Kante gelagert und darf sich drehen. | 0.385: Dieser Wert entsteht, wenn das Lager im Viertelmodell auch in Längsrichtung hält (Festlager). Die Längsrichtung hält schon die Symmetrie, am Lager bleibt ein Loslager.">
</div>

### Die größte von-Mises-Vergleichsspannung in Balkenmitte \(\sigma_\text{von Mises}\) in MPa

An den Lagern ist die Spannung singulär (wie in Praktikum 3), deshalb in Balkenmitte auswerten. Im Viertelmodell ist das die Symmetriefläche.

<div class="numeric-question" data-answer="27.784" data-tolerance="0.25" data-points="5" data-attempts="5"  data-hints="Kraft durch 4 geteilt? Material auf 210 GPa gestellt und Netzgröße 15 mm? Symmetrieeinstellungen richtig übernommen? In Balkenmitte ausgewertet?">
</div>

<!-- Lösungsbilder - werden automatisch angezeigt, wenn alle Fragen beantwortet sind -->
<div class="solution-images">

🎯 <strong>Lösung</strong>

<figure style="text-align:center;">
  <img src="../images/Symmetrie_xz.png" alt="Symmetrieebene x-z" width="600">
  <figcaption>Symmetrieebene x-z</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Symmetrie_yz.png" alt="Symmetrieebene y-z" width="600">
  <figcaption>Symmetrieebene y-z</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Uebung01_umax.png" alt="maximale Durchbiegung" width="900">
  <figcaption>Maximale Durchbiegung</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Uebung01_sigmamax.png" alt="maximale Vergleichsspannung" width="900">
  <figcaption>Maximale Vergleichsspannung</figcaption>
</figure>

</div>
