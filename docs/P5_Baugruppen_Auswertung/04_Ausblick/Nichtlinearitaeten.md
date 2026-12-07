---
icon: material/chart-bell-curve-cumulative
hide:
  - toc
sektion: Ausblick
title: Nichtlinearitäten
order: 340
kurz: "Zusammenfassung: linear, nichtlinear und wie es im Master weitergeht"
thumb: images/Nichtlinearitaeten.excalidraw.png
---

# :material-chart-bell-curve-cumulative: Nichtlinearitäten

Bis Praktikum 4 waren alle Rechnungen linear. Am Flanschrohr haben Sie zum ersten Mal nichtlinear gerechnet. Diese Seite fasst zusammen, was linear und nichtlinear unterscheidet, und zeigt, wie es nach dieser Veranstaltung weitergeht.

## Linear: Die Feder bleibt gleich steif

Linear heißt: Die Steifigkeit des Modells bleibt gleich, egal wie groß die Last ist. Das [Bild der Feder](../01_Verbindungen/Flanschrohr_Share_Topology.md#was-heit-linear) dazu: doppelte Kraft, doppelter Weg.

Dieselbe Feder beantwortet auch, was ein steiferes Bauteil ändert. Es kommt darauf an, was vorgegeben ist:

<!-- linear-steifigkeit:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 860 330" width="860" style="max-width:100%;height:auto" role="img" aria-label="Links ist die Kraft vorgegeben: Die doppelt so steife Feder dehnt sich nur halb so weit, die Kraft bleibt gleich. Rechts ist der Weg vorgegeben: Der Weg bleibt gleich, die doppelt so steife Feder braucht die doppelte Kraft.">
<defs><marker id="p5ls-p009EE3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker><marker id="p5ls-pE53009" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<rect x="20" y="8" width="400" height="314" rx="8" fill="none" stroke="#E2E8EC"/>
<text x="220.0" y="36.0" text-anchor="middle" font-size="20" font-weight="700" fill="#022541">Kraft vorgegeben</text>
<text x="220.0" y="58.0" text-anchor="middle" font-size="15" fill="#7A858B">Last ist eine Kraft oder ein Druck</text>
<line x1="50" y1="82" x2="50" y2="142" stroke="#2E3639" stroke-width="3"/>
<line x1="50" y1="82" x2="40" y2="92" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="94" x2="40" y2="104" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="106" x2="40" y2="116" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="118" x2="40" y2="128" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="130" x2="40" y2="140" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="50.0,112.0 62.0,112.0 71.2,99.0 89.7,125.0 108.1,99.0 126.6,125.0 145.0,99.0 163.4,125.0 181.9,99.0 200.3,125.0 218.8,99.0 228.0,112.0 240.0,112.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="240.0" y="94" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M270.0,112.0 L340.0,112.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="305.0" y="100.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">F</text>
<line x1="160" y1="86" x2="160" y2="156" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M163.0,150.0 L237.0,150.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="200.0" y="172.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u</text>
<text x="54.0" y="76.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">Feder</text>
<line x1="50" y1="184" x2="50" y2="244" stroke="#2E3639" stroke-width="3"/>
<line x1="50" y1="184" x2="40" y2="194" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="196" x2="40" y2="206" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="208" x2="40" y2="218" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="220" x2="40" y2="230" stroke="#2E3639" stroke-width="1.2"/>
<line x1="50" y1="232" x2="40" y2="242" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="50.0,214.0 62.0,214.0 69.0,201.0 83.0,227.0 97.0,201.0 111.0,227.0 125.0,201.0 139.0,227.0 153.0,201.0 167.0,227.0 181.0,201.0 188.0,214.0 200.0,214.0" fill="none" stroke="#022541" stroke-width="5" stroke-linejoin="round"/>
<rect x="200.0" y="196" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M230.0,214.0 L300.0,214.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="265.0" y="202.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">F</text>
<line x1="160" y1="188" x2="160" y2="258" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M163.0,252.0 L197.0,252.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="180.0" y="274.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u / 2</text>
<text x="54.0" y="178.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">doppelt so steif</text>
<text x="220.0" y="304.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">Weg halb so groß, Kraft gleich</text>
<rect x="450" y="8" width="400" height="314" rx="8" fill="none" stroke="#E2E8EC"/>
<text x="650.0" y="36.0" text-anchor="middle" font-size="20" font-weight="700" fill="#022541">Weg vorgegeben</text>
<text x="650.0" y="58.0" text-anchor="middle" font-size="15" fill="#7A858B">Last ist eine Verschiebung</text>
<line x1="480" y1="82" x2="480" y2="142" stroke="#2E3639" stroke-width="3"/>
<line x1="480" y1="82" x2="470" y2="92" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="94" x2="470" y2="104" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="106" x2="470" y2="116" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="118" x2="470" y2="128" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="130" x2="470" y2="140" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="480.0,112.0 492.0,112.0 501.2,99.0 519.7,125.0 538.1,99.0 556.6,125.0 575.0,99.0 593.4,125.0 611.9,99.0 630.3,125.0 648.8,99.0 658.0,112.0 670.0,112.0" fill="none" stroke="#022541" stroke-width="2.5" stroke-linejoin="round"/>
<rect x="670.0" y="94" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M700.0,112.0 L760.0,112.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="730.0" y="100.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">F</text>
<line x1="590" y1="86" x2="590" y2="156" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M593.0,150.0 L667.0,150.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="630.0" y="172.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u</text>
<text x="484.0" y="76.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">Feder</text>
<line x1="480" y1="184" x2="480" y2="244" stroke="#2E3639" stroke-width="3"/>
<line x1="480" y1="184" x2="470" y2="194" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="196" x2="470" y2="206" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="208" x2="470" y2="218" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="220" x2="470" y2="230" stroke="#2E3639" stroke-width="1.2"/>
<line x1="480" y1="232" x2="470" y2="242" stroke="#2E3639" stroke-width="1.2"/>
<polyline points="480.0,214.0 492.0,214.0 501.2,201.0 519.7,227.0 538.1,201.0 556.6,227.0 575.0,201.0 593.4,227.0 611.9,201.0 630.3,227.0 648.8,201.0 658.0,214.0 670.0,214.0" fill="none" stroke="#022541" stroke-width="5" stroke-linejoin="round"/>
<rect x="670.0" y="196" width="26" height="36" rx="3" fill="#F2F6F9" stroke="#022541" stroke-width="1.5"/>
<path d="M700.0,214.0 L820.0,214.0" fill="none" stroke="#E53009" stroke-width="3.5" marker-end="url(#p5ls-pE53009)"/>
<text x="760.0" y="202.0" text-anchor="middle" font-size="20" font-weight="700" fill="#E53009">2 F</text>
<line x1="590" y1="188" x2="590" y2="258" stroke="#7A858B" stroke-dasharray="4 4"/>
<path d="M593.0,252.0 L667.0,252.0" fill="none" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5ls-p009EE3)" marker-start="url(#p5ls-p009EE3)"/>
<text x="630.0" y="274.0" text-anchor="middle" font-size="20" font-weight="700" fill="#009EE3">u</text>
<text x="484.0" y="178.0" text-anchor="start" font-size="14" font-style="italic" fill="#7A858B">doppelt so steif</text>
<text x="650.0" y="304.0" text-anchor="middle" font-size="18" font-weight="700" fill="#022541">Weg gleich, Kraft doppelt so groß</text>
</g>
</svg>
</figure>
<!-- linear-steifigkeit:ende -->

!!! tip "Erkenntnis: Was ein steiferes Bauteil ändert"
    - Wenn die Last eine Kraft oder ein Druck ist und der E-Modul doppelt so groß, dann ist die Verformung halb so groß. Die Spannung bleibt gleich, solange alle Bauteile denselben Werkstoff haben.
    - Wenn die Last eine vorgegebene Verschiebung ist (`Displacement`), dann bleibt die Verformung gleich, und die Spannung ist doppelt so groß.
    - Beides gilt nur, solange die Rechnung linear ist.

## Nichtlinear: Die Feder ändert sich

Nichtlinear heißt: Die Steifigkeit ändert sich mit der Last. Die Feder wird unterwegs weicher oder steifer.

Den Test „Last verdoppeln“ haben Sie am Flanschrohr viermal gemacht:

| Rechnung | 4 MPa | 8 MPa | Ergebnis des Tests |
|---|---|---|---|
| Ein Stück | 66,2 MPa | 132,4 MPa | doppelt: linear |
| Alles verklebt | 66,3 MPa | 132,6 MPa | doppelt: linear |
| Fuge mit Reibung | 37 273 N | 74 547 N | doppelt, obwohl nichtlinear gerechnet: Die Fuge ist von Anfang an offen |
| Schraube vorgespannt | 45 046 N | 79 326 N | nicht doppelt: Die Fuge geht unterwegs auf |

## Drei Ursachen

Am Flanschrohr war es der Kontakt. Es gibt zwei weitere Ursachen:

<figure style="text-align:center;">
  <img src="../images/Nichtlinearitaeten.excalidraw.png" alt="Drei Kraft-Weg-Kurven neben der linearen Geraden: Kontakt wird steifer, sobald sich ein Spalt schließt; ein dünnes Blech wird steifer, sobald es sich spannt; ein Werkstoff wird weicher, sobald er fließt" width="900">
  <figcaption>Drei Ursachen, drei Kennlinien: gestrichelt jeweils die lineare Rechnung</figcaption>
</figure>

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

## Wie es weitergeht

Diese Veranstaltung endet mit der ersten nichtlinearen Rechnung. Von den drei Ursachen haben Sie eine selbst gerechnet:

| Ursache | In dieser Veranstaltung | Was dahinter noch kommt |
|---|---|---|
| Kontakt | gerechnet: Trennfuge und Schraube am Flanschrohr | |
| Werkstoff | nur als Warnzeichen: Spannung über der Streckgrenze | Plastizität: Der Werkstoff fließt und bleibt verformt |
| Geometrie | nur als Warnzeichen und in [Knicken und Beulen](Beulen.md) | große Verformungen: Die Form ändert sich so stark, dass sie die Steifigkeit ändert |

Im Masterstudium geht es in der Spezialisierung Computational Mechanics genau mit diesen Themen weiter:

- 1. Semester: Theorie der FEM
- 2. Semester: Nichtlineare Strukturmechanik, mit den drei Ursachen aus der Tabelle oben
- 3. Semester: Bauteilbewertung, zum Beispiel sprödes Versagen ([Duktil oder spröde](../03_Auswertung/Festigkeit.md))
