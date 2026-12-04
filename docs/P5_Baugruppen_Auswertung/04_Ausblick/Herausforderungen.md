---
icon: material/format-list-checks
hide:
  - toc
sektion: Ausblick
title: Übersicht, reale FEM-Berechnung
order: 330
kurz: Was bei einer echten Berechnung alles zu entscheiden ist
thumb: ../01_Verbindungen/images/Verbindungen.excalidraw.png
---

# :material-format-list-checks: Übersicht: Herausforderungen der realen FEM-Berechnung

Am Flanschrohr ist fast alles aufgetaucht, was eine echte Berechnung schwierig macht. Die Tabelle ordnet es und zeigt, wo es im Kurs vorkam.

| Herausforderung | Die Frage dahinter | Im Kurs |
|---|---|---|
| Geometrie vereinfachen | Welche Details ändern das Ergebnis an der Stelle, die zählt? | [Praktikum 2](../../P2_Geometrie_Randbedingungen/index.md) |
| Lager und Lasten | Bildet das Lager ab, was das Bauteil wirklich hält? | [Praktikum 2](../../P2_Geometrie_Randbedingungen/index.md), Lager „y = 0“ am Flanschrohr |
| Netz und Singularitäten | Ändert sich das Ergebnis mit feinerem Netz noch? Ist die Spitze echt? | [Praktikum 3](../../P3_Vernetzung/index.md), Lochrand in „Duktil oder spröde“ |
| Abstraktionen | Reicht ein Schnitt, eine Schale, ein Balken, eine Symmetrie? | [Praktikum 4](../../P4_Abstraktionen/index.md), Viertelmodell, [Schraube als Balken](../02_Schraube/Beam.md) |
| Verbindungen und Kontakte | Darf die Fuge aufgehen oder gleiten? | [Linearer Kontakt](../01_Verbindungen/Kontakt_linear.md), [Nichtlinearer Kontakt](../01_Verbindungen/Kontakt_nichtlinear.md), [Schraube liegt auf](../02_Schraube/Vorspannung.md) |
| Reihenfolge der Lasten | Was passiert zuerst? | [Schraube vorgespannt](../02_Schraube/Vorspannung.md) |
| Werkstoff und Versagen | Fließt der Werkstoff, oder bricht er? Welche Spannung zählt? | [Duktil oder spröde](../03_Auswertung/Festigkeit.md) |
| Nichtlinearität | Ändert sich die Steifigkeit mit der Last? Durch Kontakt, Fließen oder große Verformung | [Fuge mit Reibung](../01_Verbindungen/Kontakt_nichtlinear.md), [Nichtlinearitäten](Nichtlinearitaeten.md) |
| Stabilität | Kann das Bauteil unter Druck ausweichen? | [Knicken und Beulen](Beulen.md) |
| Ergebnisse prüfen | Passen Verformung, Kräfte und Spannung zusammen? | [Ergebnisse prüfen](../03_Auswertung/Pruefen.md) |

## Wie ändert sich die Last mit der Zeit?

Alle Rechnungen im Kurs waren statisch. Ob das reicht, hängt davon ab, wie sich die Last mit der Zeit ändert.

| Lastart | Was das heißt | Wie man rechnet | Beispiel |
|---|---|---|---|
| statisch | Die Last ändert sich so langsam, dass Trägheit keine Rolle spielt | statische Rechnung (`Static Structural`), wie im Kurs | Innendruck, Eigengewicht |
| dynamisch | Die Last ändert sich schnell, Masse und Trägheit zählen | zuerst die Eigenfrequenzen rechnen (`Modal`). Liegt die Anregung weit unter der ersten Eigenfrequenz, dann reicht statisch | Stoß, Motor, Unwucht |
| zyklisch | Die Last wiederholt sich viele Male | Ermüdung: Maßgebend sind der Ausschlag der Spannung, die Mittelspannung und die Kerben, nicht der Höchstwert | Druckschwankungen in der Leitung, Fahrrad |

!!! info "Zurück zur Schraube"
    Wenn der Druck im Flanschrohr schwankt, dann schwankt die Kraft in einer vorgespannten Schraube nur wenig, solange die Fuge zu bleibt ([Schraube vorgespannt](../02_Schraube/Vorspannung.md)). Der kleine Ausschlag ist der Grund, warum vorgespannte Schrauben unter zyklischer Last lange halten. Klafft die Fuge, dann bekommt die Schraube den ganzen Ausschlag ab.

<!-- ENTWURF: Grafik (Excalidraw) mit den Herausforderungen als Landkarte um das Flanschrohr, Felix entscheidet. -->
