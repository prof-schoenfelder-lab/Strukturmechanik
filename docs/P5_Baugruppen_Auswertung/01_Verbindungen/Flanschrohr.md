---
icon: material/pipe
hide:
  - toc
sektion: Verbindungen und Kontakte
title: Das Flanschrohr
order: 40
kurz: Ein Modell für alle Stufen, Viertel mit einer Schraube
thumb: images/Flanschrohr_Viertel.png
typ: beispiel
---

# :material-pipe: Das Flanschrohr

Ein Rohr ist längs in zwei Halbschalen geteilt, wie eine Rohrschelle. Seitliche Flansche halten die Schalen mit vier Schrauben M10 zusammen, innen steht Druck. An diesem einen Modell probieren Sie in Stufen aus, was Kontakte, Schrauben und Werkstoff mit dem Ergebnis machen. Jeder Teil des Praktikums hat seine Stufen: Teil 1 Stufe 0 und 1, Teil 2 Stufe 2 bis 4, Teil 3 Stufe 5, Teil 4 Stufe 6.

<figure style="text-align:center;">
  <img src="../images/Flanschrohr_Viertel.png" alt="Querschnitt und Draufsicht des Flanschrohrs: Rohr außen 100 mm, Wand 4 mm, 200 mm lang, Flansche 2 mal 8 mm dick und 35 mm breit, vier Schrauben M10 bei 50 mm von der Mitte; modelliert wird ein Viertel mit einer Schraube" width="900">
</figure>

!!! bug "ENTWURF: Archiv und Werte fehlen"
    - Das Archiv `Flanschrohr.wbpz` ist noch nicht gebaut. Die Geometrie liegt als STEP-Datei vor (`planning/p5-modelle/Flanschrohr_Viertel.step`).
    - Alle Werte aus ANSYS (Schraubenkraft, Spalt, Spannung, Rechenzeit) kommen aus dem Pool.

## Gegeben

### Archiv mit Geometrie, Material, Netz und Lagerung

[:material-paperclip: Flanschrohr.wbpz](assets/Flanschrohr.wbpz)

Wie das Archiv importiert wird, steht in [Praktikum 2, Übung 1](../../P2_Geometrie_Randbedingungen/01_Geometrie_anpassen/Uebung-1.md#archiv-importieren).

### Geometrie

Drei Körper: obere Halbschale mit Flansch, untere Halbschale mit Flansch, Schraube mit Kopf und Mutter (ein Körper, ohne Gewinde, Loch 11 mm).

### Material

Stahl (`Structural Steel`) für alle Körper

### Randbedingungen

- Symmetrie an den beiden Schnittflächen ([Praktikum 4](../../P4_Abstraktionen/01_Symmetrie/Umsetzung.md))
- Lager: an einem Eckpunkt der unteren Halbschale, unten in beiden Symmetrieebenen, nur die Verschiebung quer zur Trennfuge gesperrt (`Displacement`, y = 0)
- Innendruck: 4 MPa an der Innenfläche beider Halbschalen (`Pressure`)
- Vorspannkraft (ab Stufe 3): 29,6 kN, Reibungszahl 0,12

!!! info "Warum ein Viertel?"
    - Zwei Symmetrieebenen: eine trennt den linken vom rechten Flansch, die andere liegt quer zum Rohr zwischen den beiden Schrauben einer Seite.
    - Im Viertel steckt genau eine ganze Schraube. Eine halbe Schraube bräuchte die halbe Vorspannkraft, und eine Balkenschraube lässt sich nicht halbieren.
    - Die Trennfuge selbst ist keine Symmetrieebene: Dort sitzt der Kontakt, um den es geht.

!!! info "Warum das Lager y = 0?"
    Die Symmetrie hält die Halbschalen nur in x und z. Quer zur Fuge (y) könnten beide Schalen zusammen wegfliegen. Das Lager hält die untere Schale an einem Punkt fest. Ein Punkt reicht und legt nur die Lage fest: Das Rohr kann sich unter Druck frei aufweiten. Weil der Innendruck im Gleichgewicht ist, trägt das Lager nichts. Die obere Schale hängt nur an Schraube und Kontakt.

## So arbeiten Sie in jeder Stufe

1. Vorher aufschreiben, was Sie erwarten: Trägt die Schraube? Geht die Fuge auf?
2. Rechnen.
3. Drei Werte in die Tabelle eintragen und mit der Erwartung vergleichen.

| Stufe | Was geändert | Schraubenkraft | Spalt in der Fuge | größte Spannung und Ort |
|---|---|---|---|---|
| 0a | gemeinsame Topologie | | | |
| 0b | Kontakte vom Import, alle Verbund | | | |
| 1 | Trennfuge mit Reibung | | | |
| 2 | Kopf mit Reibung, Schaft frei | | | |
| 3 | Vorspannung, 4 MPa | | | |
| 3 | Vorspannung, 10 MPa | | | |
| 4 | Schraube als Balken | | | |

## Was die Handrechnung erwarten lässt

Der Innendruck drückt die Halbschalen auseinander. Diese Kraft tragen die vier Schrauben gemeinsam:

$$
F_A = \frac{p \cdot d_i \cdot L}{4}
$$

- $F_A$: Betriebskraft je Schraube in N
- $p$: Innendruck in MPa
- $d_i$: Innendurchmesser, 92 mm
- $L$: Länge des Rohrs, 200 mm
- 4: Zahl der Schrauben

| Innendruck | Kraft je Schraube | gegen Vorspannkraft 29,6 kN |
|---|---|---|
| 4 MPa | 18,4 kN | kleiner, die Fuge bleibt zu |
| 10 MPa | 46 kN | größer, die Fuge klafft |

- Die Handrechnung nimmt an, dass die Kraft genau in der Schraubenachse ankommt. Im Flansch sitzt die Schraube neben der Rohrwand, der Flansch biegt sich und hebelt. Wie viel das ausmacht, zeigt erst die FE-Rechnung.
- Ab welchem Druck die Fuge klafft, schätzt die Handrechnung auf etwa 6 bis 8 MPa.

<!-- ENTWURF: Rechenzeit je Stufe auf einem Pool-PC eintragen. -->
