---
hide:
 - toc
---

# Zweiseitig gelagerter Balken mit Flächenlast

Wieder unser bekanntes Beispiel, diesmal in 2D Abstraktion

<figure style="text-align:center;">
  <img src="../images/Uebung01-2D.excalidraw.png" alt="Uebung 1 2D" width="400" class="no-lightbox">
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

- Netzgröße global: \(5\,\mathrm{mm}\) (in 2D können wir feiner vernetzen)

### Randbedingungen

**Lagerung:**

- entsprechend Skizze

**Belastung:**

- Gleichmäßig verteilte Belastung mit einer resultierenden Kraft  
  \(F = 1000\,\mathrm{N}\) über die gesamte Balkenlänge  
  (entspricht einer Streckenlast \(q_0 = 1\,\mathrm{N/mm}\)).

## Aufgabenstellung

!!! abstract "Die Aufgabe mit der 2D Abstraktion / Ebener Spannungszustand lösen"

!!! abstract "Zusatz: Alle möglichen Symmetrien verwenden"


## Hinweise


??? tip "<code>HINWEIS</code>: Geometrie (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/02_ESZ/Umsetzung.md:Geometrie"

??? tip "<code>HINWEIS</code>: Workbench Projektmenü Einstellungen (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/02_ESZ/Umsetzung.md:WBProjektmenue"

??? tip "<code>HINWEIS</code>: Mechanical (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/02_ESZ/Umsetzung.md:Mechanical"

??? tip "<code>HINWEIS</code>: Zusatz Symmetrie in 2D (klicken zum aufklappen)"

    Wie in 3D, nur sitzt die `Symmetry Region` in 2D auf der Schnittkante statt auf einer Fläche. Im Halbmodell wirkt die halbe Kraft (500 N).

## Gesucht

Die folgenden Größen berechnen:

### Die maximale Durchbiegung im Bauteil \(u_\text{max}\) in mm

<div class="numeric-question" data-answer="0.921" data-tolerance="0.03" data-points="5" data-attempts="5"  data-hints="Dicke auf 30mm gestellt? Kraft in negative y-Richtung? Netzgröße 5 mm eingestellt?" data-diagnose="0.967: Dieser Wert entsteht mit dem Standardmaterial Structural Steel (E = 200 GPa) statt des vorgegebenen Stahls (E = 210 GPa). Ist das vorgegebene Material angelegt und dem Körper zugeordnet? | 0.405: Dieser Wert entsteht, wenn beide Lager Festlager sind. Laut Skizze ist das rechte ein Loslager. | 0.1855: Dieser Wert entsteht, wenn die Stirnkanten fest eingespannt sind (Fixed Support). Laut Skizze sitzen die Lager nur an den unteren Eckpunkten. | 0.839: Dieser Wert entsteht mit Plane Strain statt Plane Stress. Unter Geometry das 2D Behavior auf Plane Stress stellen. | 25.18: Dieser Wert entsteht mit Plane Strain statt Plane Stress: ANSYS rechnet dann je Millimeter Tiefe. Unter Geometry das 2D Behavior auf Plane Stress stellen und die Dicke eintragen. | 27.66: Dieser Wert entsteht ohne eingetragene Dicke. Bei Plane Stress die Dicke 30 mm eintragen.">
</div>

### Die größte von-Mises-Vergleichsspannung in Balkenmitte \(\sigma_\text{von Mises}\) in MPa

An den Lagern ist die Spannung singulär (wie in Praktikum 3), deshalb in Balkenmitte auswerten.

<div class="numeric-question" data-answer="27.784" data-tolerance="0.25" data-points="5" data-attempts="5"  data-hints="Dicke auf 30mm gestellt? Kraft in negative y-Richtung? Netzgröße 5 mm eingestellt? In Balkenmitte ausgewertet?">
</div>

<!-- Lösungsbilder - werden automatisch angezeigt, wenn alle Fragen beantwortet sind -->
<div class="solution-images">

🎯 <strong>Lösung</strong>

<figure style="text-align:center;">
  <img src="../images/Uebung01_2D_umax.png" alt="maximale Durchbiegung" width="900">
  <figcaption>Maximale Durchbiegung</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Uebung01_2D_sigmamax.png" alt="maximale Vergleichsspannung" width="900">
  <figcaption>Maximale Vergleichsspannung</figcaption>
</figure>

</div>
