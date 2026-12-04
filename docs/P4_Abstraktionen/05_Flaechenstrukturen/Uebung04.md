---
hide:
 - toc
---

# Durchbiegung von Photovoltaikwafern im Carrier

In der Herstellung von Solarzellen werden die Rohlinge (sogenannte Wafer) in Carriern gelagert:

<figure style="text-align:center;">
  <img src="../images/Wafer_Carrier.jpg" alt="Wafer Carrier" width="400" class="no-lightbox">
</figure>

Bei besonders dünnen Wafern und bei der vertikalen Ausrichtung der Carrier kann es da bereits zu sehr großen Durchbiegungen durch das Eigengewicht kommen, die wir nun berechnen wollen:

<figure style="text-align:center;">
  <img src="../images/Uebung04.excalidraw.png" alt="Uebung 4 - Wafer im Carrier" width="800" class="no-lightbox">
</figure>

## Gegeben

### Material

multikristallines Silizium

- Elastizitätsmodul: \(E = 163\,\mathrm{GPa}\)
- Querkontraktionszahl: \(\nu = 0{,}22\)
- Dichte: \(\rho = 2329\,\mathrm{kg/m^3}\)

### Symmetrie

- Eine Viertelsymmetrie verwenden

### Geometrie

- Wafergrundfläche: \(156\,\mathrm{mm}\) x \(156\,\mathrm{mm}\)
- Waferdicke: \(0{,}1\,\mathrm{mm}\)
- Lage: in der x-y-Ebene, das Eigengewicht wirkt in negativer z-Richtung

### Vernetzung

- Netzgröße global: \(1\,\mathrm{mm}\)

### Randbedingungen

**Lagerung:**

- An den Mittelpunkten der Kanten wird der Wafer jeweils in z-Richtung gehalten
- Die restliche Lagerung erfolgt durch die Symmetrie

**Belastung:**

- `Standard Earth Gravity` hinzufügen (über die Dichte des Materials wird dadurch die Durchbiegung durch das Eigengewicht berechnet)  

## Aufgabenstellung

!!! abstract "Die Aufgabe mit der 2D-Abstraktion mit SHELL-Elementen und Viertelsymmetrie lösen"

## Hinweise

??? tip "<code>HINWEIS</code>: Flächen erstellen (klicken zum Aufklappen)"

    --8<-- "P4_Abstraktionen/05_Flaechenstrukturen/Umsetzung.md:Flaechen_erstellen"

??? tip "<code>HINWEIS</code>: Dicke einstellen (klicken zum Aufklappen)"

    --8<-- "P4_Abstraktionen/05_Flaechenstrukturen/Umsetzung.md:Dicke_einstellen"

??? tip "<code>HINWEIS</code>: Symmetrie und Lager bei Schalen (klicken zum Aufklappen)"

    - Symmetrie: `Symmetry Region` auf die zwei Schnittkanten des Viertels. Bei Schalen sperrt sie dabei auch Drehungen.
    - Lager: Die beiden Kantenmitten sind Ecken des Viertels. Dort nur die Verschiebung senkrecht zur Platte sperren (`Displacement`, z = 0), den Rest übernimmt die Symmetrie.

??? tip "<code>HINWEIS</code>: Elementdarstellung (klicken zum Aufklappen)"

    --8<-- "P4_Abstraktionen/05_Flaechenstrukturen/Umsetzung.md:Elementdarstellung"

## Gesucht

Die folgenden Größen berechnen:

### Die maximale Durchbiegung im Bauteil \(u_\text{max}\) in mm

<div class="numeric-question" data-answer="0.4328" data-tolerance="0.02" data-points="5" data-attempts="5"  data-hints="Material zugeordnet? Dicke auf 0,1mm gestellt? Symmetrie richtig eingestellt? Gewichtskraft in richtige Richtung? Punkte nur in z-Richtung festhalten? (restliche Lagerung macht Symmetrie) Netzgröße 1 mm eingestellt?" data-diagnose="1.1365: Dieser Wert entsteht mit dem Standardmaterial Structural Steel (E = 200 GPa, Dichte 7850 kg/m³) statt Silizium. Ist das vorgegebene Material angelegt und der Fläche zugeordnet? | 0.2442: Dieser Wert entsteht, wenn die Schnittkanten fest eingespannt sind (Fixed Support) statt mit Symmetrie gelagert.">
</div>

<!-- Lösungsbilder - werden automatisch angezeigt, wenn alle Fragen beantwortet sind -->
<div class="solution-images">

🎯 <strong>Lösung</strong>

<p>Im Lösungsbild liegt der Wafer in der x-z-Ebene, die Schwerkraft wirkt in negativer y-Richtung. Das ist gleichwertig zur x-y-Ebene der Aufgabe.</p>

<figure style="text-align:center;">
  <img src="../images/Uebung04_Sym.png" alt="Symmetrie" width="900">
  <figcaption>Symmetrie</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Uebung04_RB.png" alt="Randbedingungen" width="900">
  <figcaption>Randbedingungen</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Uebung04_umax.png" alt="maximale Durchbiegung" width="900">
  <figcaption>maximale Durchbiegung</figcaption>
</figure>

<p><strong>Ausblick:</strong> Die Durchbiegung (0,43 mm) ist gut viermal so groß wie die Dicke (0,1 mm). Die lineare Rechnung (Voreinstellung, hier gefragt) setzt kleine Durchbiegungen voraus und ist deshalb nur eine Näherung. Genauer rechnet Mechanical mit <code>Strukturbaum → Analysis Settings</code> und dort <code>Detailfenster → Large Deflection: On</code>.</p>

</div>
