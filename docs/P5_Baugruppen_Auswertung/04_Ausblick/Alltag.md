---
icon: material/message-alert-outline
hide:
  - toc
sektion: Ausblick
title: Meldungen lesen
order: 320
kurz: Die häufigsten Meldungen von Mechanical und was zu tun ist
thumb: images/Nichtlinearitaeten.excalidraw.png
---

# :material-message-alert-outline: Meldungen lesen

Mechanical schreibt Warnungen und Fehler ins Fenster `Messages`. Die Meldung nennt meist schon die Ursache. Die häufigsten:

| Meldung | Was sie bedeutet | Was tun |
|---|---|---|
| „One or more parts may be underconstrained and experiencing rigid body motion“ | Ein Bauteil hat keinen Halt | Lager und Kontakte prüfen: Hängt jedes Bauteil an etwas? |
| „An internal solution magnitude limit was exceeded“ | Meist dasselbe: Ein Bauteil ist nicht gehalten, oder eine Last ist um Größenordnungen zu groß | Lager, Kontakte und Einheiten der Lasten prüfen |
| „The deformation is large compared to the model bounding box“ | Die Verschiebung ist größer als ein Zehntel des Modells | Lasten, Einheiten und Dicken prüfen |
| „One or more contact regions may not be in initial contact“ | Zwischen zwei Kontaktflächen ist am Anfang ein Spalt | Kontaktflächen und Geometrie prüfen |
| „The solver engine was unable to converge“ | Eine nichtlineare Rechnung findet kein Gleichgewicht | Lagerung, Höhe der Last und Kontaktart prüfen |
| „The solver has found conflicting DOF constraints“ | Zwei Lager verlangen am selben Knoten Verschiedenes | überlappende Lager suchen |

Wenn ein Bauteil keinen Halt hat, dann bricht die Rechnung in der Regel ab. Weitere Fehlerquellen stehen in der [Fehler-Checkliste](../../00_FAQ/Fehler_checkliste.md).

