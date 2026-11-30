---
icon: material/link-variant
hide:
  - toc
sektion: Verbindungen und Kontakte
title: Bauteile verbinden
order: 10
kurz: Was Mechanical beim Import anlegt und welche Wege es gibt
thumb: images/Verbindungen.excalidraw.png
---

# :material-link-variant: Bauteile verbinden

Bisher waren Ihre Bauteile immer ein Stück: Mit gemeinsamer Topologie (`Share Topology`) teilen sich die Körper die Knoten, das Netz läuft durch. Sind die Körper getrennt vernetzt, dann muss Mechanical wissen, wie sie zusammenhängen. Dafür gibt es zwei Wege, beide stehen im Strukturbaum unter `Connections`.

<figure style="text-align:center;">
  <img src="../images/Verbindungen.excalidraw.png" alt="Flansch des Flanschrohrs dreimal: als ein Stück mit gemeinsamen Knoten in der Fuge; mit Kontakt, wobei die Fuge an der Rohrwand aufgeht und rechts der Schraube drückt; mit der Schraube als Balken, der Kopf- und Mutterauflage über eine Linie verbindet" width="900">
</figure>

## Verbindung: Punkt an Punkt

- Eine Verbindung koppelt zwei Stellen über einen Punkt oder eine Linie: Gelenk (`Joint`), Feder (`Spring`) oder Balken (`Beam`).
- Sie legen fest, was übertragen wird: welche Bewegungen gesperrt sind, wie steif die Feder ist, wie dick der Balken.
- Was zwischen den Flächen passiert, sieht die Rechnung nicht.
- Am Flanschrohr: die Schraube als Balken in [Stufe 4](../02_Schraube/Beam.md).

## Kontakt: Fläche an Fläche

- Ein Kontakt verbindet zwei Flächen, die sich berühren. Mechanical prüft an jeder Stelle, ob sie aufeinander drücken, abheben oder gleiten.
- Was erlaubt ist, legt die [Kontaktart](Kontakte.md) fest.
- Die Rechnung zeigt, wo die Fuge drückt und wo sie aufgeht.
- Am Flanschrohr: Trennfuge und Kopfauflage ab [Stufe 0b](Stufe_0_1.md).
