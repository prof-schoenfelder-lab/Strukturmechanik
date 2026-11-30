---
icon: material/link-variant
hide:
  - toc
sektion: Verbindungen und Kontakte
title: Bauteile verbinden
order: 10
kurz: Gemeinsame Topologie oder Kontakt
thumb: images/Verbindungen.excalidraw.png
---

# :material-link-variant: Bauteile verbinden

Bisher waren Ihre Bauteile immer ein Stück: Mit gemeinsamer Topologie (`Share Topology`) teilen sich die Körper die Knoten, das Netz läuft durch. Jetzt sind die Körper getrennt vernetzt. Dann muss Mechanical wissen, wie sie zusammenhängen: Dafür gibt es den Kontakt.

<figure style="text-align:center;">
  <img src="../images/Verbindungen.excalidraw.png" alt="Flansch des Flanschrohrs unter Zug zweimal: als ein Stück mit gemeinsamen Knoten in der Fuge, an Kopf, Schaft und Mutter der Schraube; als zwei Körper mit Kontakt, wobei die Fuge an der Rohrwand aufgeht, rechts der Schraube drückt und Kopf und Mutter flächig aufliegen" width="640">
</figure>

| | gemeinsame Topologie | Kontakt |
|---|---|---|
| Netz | eins, die Körper teilen sich die Knoten | je Körper eins |
| Fuge | hält immer, auch auf Zug | drückt, hebt ab oder gleitet, je nach [Kontaktart](Kontakte.md) |
| eingestellt in | SpaceClaim, `Share Topology` | Mechanical, `Connections → Contacts` |

Wie sich das am Flanschrohr auswirkt, probieren Sie in [Stufe 0 und 1](Stufe_0_1.md) aus.
