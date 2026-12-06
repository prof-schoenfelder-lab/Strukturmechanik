---
icon: material/chart-bell-curve-cumulative
hide:
  - toc
sektion: Ausblick
title: Nichtlinearitäten
order: 300
kurz: Wann eine lineare Rechnung nicht mehr gilt
thumb: images/Nichtlinearitaeten.excalidraw.png
---

# :material-chart-bell-curve-cumulative: Nichtlinearitäten

Bis Praktikum 4 waren alle Rechnungen linear. Mit der Trennfuge am Flanschrohr haben Sie die erste nichtlineare Rechnung gemacht: Kontakt ist eine von drei Ursachen. Die beiden anderen, Fließen und große Verformungen, sind Stoff späterer Veranstaltungen. Hier geht es darum, zu erkennen, wann eine lineare Rechnung an ihre Grenze kommt.

## Linear und nichtlinear

Linear heißt: Die Steifigkeit des Modells bleibt gleich, egal wie groß die Last ist. Doppelte Last ergibt doppelte Verformung und doppelte Spannung, wie bei [„Ein Stück“](../01_Verbindungen/Flanschrohr_Share_Topology.md#was-heit-linear) geprüft.

Nichtlinear heißt: Die Steifigkeit ändert sich mit der Last. Im [Bild der Feder](../01_Verbindungen/Flanschrohr_Share_Topology.md#was-heit-linear): Die Feder wird unterwegs weicher oder steifer.

Den Test „Last verdoppeln“ haben Sie am Flanschrohr viermal gemacht:

| Rechnung | 4 MPa | 8 MPa | Ergebnis des Tests |
|---|---|---|---|
| Ein Stück | 66,2 MPa | 132,4 MPa | doppelt: linear |
| Alles verklebt | 66,3 MPa | 132,6 MPa | doppelt: linear |
| Fuge mit Reibung | 37 273 N | 74 547 N | doppelt, obwohl nichtlinear gerechnet: Die Fuge ist von Anfang an offen |
| Schraube vorgespannt | 45 046 N | 79 326 N | nicht doppelt: Die Fuge geht unterwegs auf |


<figure style="text-align:center;">
  <img src="../images/Nichtlinearitaeten.excalidraw.png" alt="Drei Kraft-Weg-Kurven neben der linearen Geraden: Kontakt wird steifer, sobald sich ein Spalt schließt; ein dünnes Blech wird steifer, sobald es sich spannt; ein Werkstoff wird weicher, sobald er fließt" width="900">
  <figcaption>Drei Ursachen, drei Kennlinien: gestrichelt jeweils die lineare Rechnung</figcaption>
</figure>

## Drei Ursachen

| Ursache | Was passiert | Beispiel | Schalter in Mechanical |
|---|---|---|---|
| Kontakt | Eine Fuge geht auf oder zu, ein Bauteil legt sich an | Trennfuge am Flanschrohr ab [„Fuge mit Reibung“](../01_Verbindungen/Kontakt_nichtlinear.md) | Kontaktart, die abheben kann ([Kontaktarten](../01_Verbindungen/Verbindungen.md#kontaktarten)) |
| Geometrie | Die Verformung ist so groß, dass sie die Steifigkeit ändert | Angelrute, dünnes Blech, Rohr nach dem Knicken ([Knicken und Beulen](Beulen.md)) | `Analysis Settings → Large Deflection` |
| Werkstoff | Spannung und Dehnung sind nicht mehr proportional | Fließen: Eine Büroklammer bleibt verbogen. Schraube am Flanschrohr bei [„Schraube vorgespannt“](../02_Schraube/Vorspannung.md): Nennspannung 777 MPa über der Dehngrenze von 640 MPa | Werkstoffmodell in den `Engineering Data` |

## Was sich dann ändert

- Mechanical rechnet in kleinen Lastschritten und wiederholt jeden so oft, bis das Gleichgewicht stimmt. Das dauert länger.
- Die Rechnung kann abbrechen, wenn Mechanical kein Gleichgewicht findet.
- Ergebnisse lassen sich nicht mehr hochrechnen: Doppelte Last heißt nicht doppelte Spannung.
- Lastfälle lassen sich nicht mehr überlagern, die Reihenfolge der Lasten zählt. Beispiel: erst vorspannen, dann belasten ([„Schraube vorgespannt“](../02_Schraube/Vorspannung.md)).

## Warnzeichen in einer linearen Rechnung

- Wenn die Vergleichsspannung über der Streckgrenze liegt, dann fließt der Werkstoff dort. Der Zahlenwert oberhalb der Streckgrenze ist kein echter Spannungswert.
- Wenn die Verformung groß gegen die Abmessungen des Bauteils ist, dann stimmt die lineare Rechnung nicht mehr. Mechanical meldet das selbst, sobald die Verschiebung ein Zehntel der Modellgröße übersteigt.
- Wenn sich ein dünnes Bauteil um mehr als ein Zehntel seiner Dicke durchbiegt, dann empfiehlt die ANSYS-Hilfe, mit `Large Deflection` zu rechnen.
- Wenn ein schlankes Bauteil unter Druck steht, dann kann es knicken oder beulen. Die statische Rechnung zeigt das nicht, dafür gibt es die Beulanalyse ([Knicken und Beulen](Beulen.md)).
- Wenn sich Bauteile im Verformungsbild im wahren Maßstab durchdringen, dann fehlt dort ein Kontakt.
- Wenn eine Fuge Zug überträgt, die in Wirklichkeit aufgehen würde, dann steht dort ein Kontakt mit `Bonded` (Verbund).
