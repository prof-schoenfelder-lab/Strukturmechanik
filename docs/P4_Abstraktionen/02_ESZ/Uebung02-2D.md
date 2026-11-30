---
hide:
 - toc
---

# Kragarm mit Einzelkraft

Und nun unser zweites Beispiel in 2D:

<figure style="text-align:center;">
  <img src="../images/Uebung02-2D.excalidraw.png" alt="Kragarm mit Einzelkraft" width="400" class="no-lightbox">
</figure>

## Gegeben

### Material

Aluminium

- Elastizitätsmodul $E=70 \mathrm{GPa}$
- Querkontraktionszahl $\nu=0{,}34$

### Geometrie

Balken mit rechteckigem Querschnitt

- Länge $L=500 \mathrm{mm}$
- Breite $b=30 \mathrm{mm}$
- Höhe $h=60 \mathrm{mm}$

### Vernetzung

- Netzgröße global: 5 mm

### Randbedingungen

Lagerung:

- Feste Einspannung auf der Stirnseite links

Belastung:

- Kraft $F=3000 \mathrm{N}$ am Eckpunkt oben rechts

## Aufgabenstellung

!!! abstract "Die Aufgabe mit der 2D Abstraktion / Ebener Spannungszustand lösen"

## Hinweise

??? tip "<code>HINWEIS</code>: Geometrie (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/02_ESZ/Umsetzung.md:Geometrie"

??? tip "<code>HINWEIS</code>: Workbench Projektmenü Einstellungen (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/02_ESZ/Umsetzung.md:WBProjektmenue"

??? tip "<code>HINWEIS</code>: Mechanical (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/02_ESZ/Umsetzung.md:Mechanical"

## Gesucht

### Die maximale Durchbiegung $u_{\max }$ in mm

<div class="numeric-question" data-answer="3.3462" data-tolerance="0.1" data-points="5" data-attempts="5"  data-hints="Material richtig? Dicke richtig? Kraft in negative y-Richtung? Netzgröße 5 mm eingestellt?" data-diagnose="1.171: Dieser Wert entsteht mit dem Standardmaterial Structural Steel (E = 200 GPa) statt Aluminium (E = 70 GPa). Ist das vorgegebene Material angelegt und dem Körper zugeordnet? | 2.968: Dieser Wert entsteht mit Plane Strain statt Plane Stress. Unter Geometry das 2D Behavior auf Plane Stress stellen. | 89.03: Dieser Wert entsteht mit Plane Strain statt Plane Stress: ANSYS rechnet dann je Millimeter Tiefe. Unter Geometry das 2D Behavior auf Plane Stress stellen und die Dicke eintragen. | 100.8: Dieser Wert entsteht ohne eingetragene Dicke. Bei Plane Stress die Dicke 30 mm eintragen.">
</div>
