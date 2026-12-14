# Praktikum 5 im Pool: Arbeitsblatt

Stand 02.12.2026, für ANSYS 2025 R2 im Pool. Ziel: alle Werte, Bilder und Klickwege für die P5-Seiten in einem Durchgang.

**Dateien** (Repo öffentlich, Zweig `entwurf/p5`):
github.com/prof-schoenfelder-lab/Strukturmechanik/tree/entwurf/p5/planning/p5-modelle

- `Flanschrohr_Viertel.step`: Geometrie, drei Körper
- `p5_grundmodell_mechanical.py`: legt das Grundmodell an (ungetestet, jeder Schritt meldet sich, sonst von Hand)
- dieses Blatt

**Reihenfolge und Zeit** (Muss zuerst, rund 90 min):

| Block | Was | Zeit | Rang |
|---|---|---|---|
| A | Flanschrohr anlegen, Archiv speichern, Stufe 0a | 15 min | Muss |
| B | Stufe 0b, 1, 2 | 20 min | Muss |
| C | Stufe 3 (4 MPa, 10 MPa, Rampe), Fehlvarianten | 25 min | Muss |
| D | Stufe 4 Balken | 10 min | Muss |
| E | Stufe 5 Grauguss | 10 min | Soll |
| F | Langes Rohr, Beulen | 15 min | Muss |
| G | Kragarm (Zusatzübung) | 10 min | Kann |

Werte direkt hier eintragen (oder Blatt fotografieren). Bilder immer mit `Home → Images → Image to File`, 4:1, weißer Hintergrund, Dateiname wie angegeben.

---

## A Flanschrohr anlegen (Stufe 0a)

1. Workbench: `Static Structural` anlegen, `Rechtsklick Geometry → Import Geometry → Browse`: `Flanschrohr_Viertel.step`.
2. `Rechtsklick Geometry → Edit Geometry in SpaceClaim`. Oberste Komponente auswählen, `Properties → Share Topology: Share`. SpaceClaim schließen.
   - [ ] Klickweg so richtig? Wenn nicht, echten Weg notieren: ______________________
3. `Model` öffnen. Das Skript `p5_grundmodell_mechanical.py` (aus dem GitHub-Ordner oben, `Download raw file`) baut das Grundmodell: Named Selections, Netz 2 mm, Symmetrie, Lager y = 0 am Eckpunkt x = 0, y = −50, z = 0, Innendruck 4 MPa, Kontakte benennen. `Reiter Automation → Scripting`, im Editor `Open Script` (Ordnersymbol), Datei wählen, `Run`. Ausgabe unten lesen.
   - [ ] alle Zeilen ohne `FEHLT`. Sonst nachholen: ______________________
4. **Archiv für die Studierenden:** Workbench `File → Archive`: `Flanschrohr.wbpz` (ohne Ergebnisse).
5. Lösen (Stufe 0a). Unter `Connections` kein Kontakt.

| Stufe 0a | Wert |
|---|---|
| größte Vergleichsspannung, Ort | ______ MPa, ______________ |
| Lagerkraft am Lager y = 0 (`Force Reaction`, soll etwa 0) | ______ N |
| Rechenzeit | ______ s |

---

## B Kontakte (Stufe 0b, 1, 2)

**0b:** SpaceClaim, `Share Topology: None`, schließen. Mechanical `Home → Update Geometry from Source`, dann Skript noch einmal (`Run`, es räumt selbst auf).

- [ ] Kontakte, die Mechanical anlegt (Skript listet sie): ______________________
- [ ] Gibt es einen Kontakt Schaft an Bohrung? ja / nein
- [ ] `Rechtsklick Contacts → Rename Based on Definition` gibt es so? ja / nein

Schraubenkraft ab hier: `Probe → Force Reaction`, `Location Method: Contact Region`, Kontakt „Kopf an Flansch“, y-Komponente.
Spalt: `Contact Tool` am Kontakt „Fuge“, `Gap` (Spalt ist negativ: größter Spalt = Betrag des `Minimum`) und `Status`.

**1:** „Fuge“ auf `Frictional`, 0,12. Kopf und Mutter bleiben `Bonded`. Lösen, dann Druck auf 10 MPa, lösen.

**2:** dazu „Kopf an Flansch“ `Frictional` 0,12, Mutter `Bonded`, Kontakt Schaft an Bohrung löschen (falls da). 4 und 10 MPa.

**2 Fehlversuch:** auch die Mutter `Frictional`, 4 MPa. Meldung wörtlich: ______________________________________ Danach Mutter zurück auf `Bonded`.

| Stufe | Druck | Schraubenkraft | größter Spalt | Status Fuge | größte Vergleichsspannung, Ort | Rechenzeit |
|---|---|---|---|---|---|---|
| 0b | 4 MPa | | | | | |
| 1 | 4 MPa | | | | | |
| 1 | 10 MPa | | | | | |
| 2 | 4 MPa | | | | | |
| 2 | 10 MPa | | | | | |

Bilder: `P5_S1_Spalt_4MPa.png` (Verformung überhöht), `P5_S1_Status.png` (Contact Tool Status)

---

## C Vorspannung (Stufe 3)

Ausgangspunkt Stufe 2 (Fuge und Kopf `Frictional`, Mutter `Bonded`).

1. `Analysis Settings → Number Of Steps: 2`.
2. Schaftmantel (Named Selection „P5 Schaft“), `Insert → Bolt Pretension`, `Define By: Load`, `Preload: 29600 N`.
   - [ ] In `Tabular Data` Schritt 2 auf `Lock`: steht es schon da? ja / nein. Wo gewählt: ______________________
3. Druck in `Tabular Data`: Schritt 1 = 0, Schritt 2 = 4 MPa.
4. `Probe → Bolt Pretension`, `Working Load` (Schritt 2) ablesen. Dann 10 MPa.
5. **Rampe:** Schritt 2 = 10 MPa, `Analysis Settings`, Schritt 2: `Auto Time Stepping: On`, `Define By: Substeps`, `Initial`/`Minimum Substeps: 20`. Graph `Working Load` über der Zeit.
   - [ ] `Initial Substeps` heißt so? ja / nein: ______________________

| Stufe 3 | 4 MPa | 10 MPa |
|---|---|---|
| Working Load nach Schritt 1 (soll 0, Adjustment) | | |
| Working Load nach Schritt 2 | | |
| größter Spalt Fuge | | |
| größter Kontaktdruck Fuge nach Schritt 1 und 2 | / | / |
| größte Vergleichsspannung, Ort | | |
| Rechenzeit | | |

Rampe: Druck beim Knick (Fuge klafft) etwa ______ MPa (Zeit ______)

Bilder: `P5_S3_Kurve.png` (Graph Working Load), `P5_S3_Druck_Schritt1.png`, `P5_S3_Druck_Schritt2.png` (Contact Tool Pressure)

**Fehlvarianten** (je 4 MPa, danach zurückstellen):

| Variante | Working Load |
|---|---|
| Fuge `Bonded` (mit Vorspannung) | |
| Schritt 2 `Load` statt `Lock` | |
| Vorspannung und Druck im selben Schritt (1 Schritt) | |

---

## D Schraube als Balken (Stufe 4)

Ausgangspunkt Stufe 3, 4 MPa.

1. Schraube `Rechtsklick → Suppress Body`.
2. `Connections → Insert → Beam`, `Structural Steel`, `Radius: 4,3 mm`. `Reference`: „P5 Ring Kopf“, `Mobile`: „P5 Ring Mutter“, beide `Behavior: Deformable`.
   - [ ] Klickweg stimmt? ______________________
3. `Insert → Bolt Pretension` am Beam, Schritt 1 `Load` 29600 N, Schritt 2 `Lock`.
   - [ ] Wie wählt man den Beam aus (Geometrie oder Verbindung)? ______________________
   - [ ] `Probe → Bolt Pretension` zeigt `Working Load`? ja / nein (sonst `Probe → Beam`)

| Stufe 4 | 4 MPa | 10 MPa |
|---|---|---|
| Schraubenkraft | | |
| größter Spalt Fuge | | |
| Vergleichsspannung am Loch | | |
| Rechenzeit | | |

Bild: `P5_S4_Beam.png` (Beam im Strukturbaum mit Detailfenster)

---

## E Duktil oder spröde (Stufe 5)

Stand Stufe 3, 4 MPa, Schraube wieder an.

1. Stahl: `Equivalent (von-Mises)` und `Maximum Principal`, nur die Halbschalen.
2. `Engineering Data → Engineering Data Sources → General Materials → Gray Cast Iron` hinzufügen, den Halbschalen zuweisen.
   - [ ] in der Bibliothek? ja / nein. Zugfestigkeit ______ MPa, Druckfestigkeit ______ MPa
3. Lösen, beide Spannungen. `Stress Tool → Max Tensile Stress`, `Safety Factor`.

| | Stahl | Grauguss |
|---|---|---|
| Vergleichsspannung max, Ort | | |
| 1. Hauptspannung max, Ort | | |
| Vergleichsspannung unter dem Kopf | | |
| 1. Hauptspannung unter dem Kopf | | |
| Sicherheit Max Tensile, Ort | / | |

Bilder: `P5_S5_Mises.png`, `P5_S5_HS1.png` (gleiche Skala, `Named Legends`)

---

## F Langes Rohr, Beulen (Stufe 6)

1. Neues `Static Structural`. SpaceClaim: Linie 4000 mm entlang z, `Reiter Prepare → Profiles`: Rohr. Mechanical: `Cross Sections`, außen 100, Wand 4 (Ri 46, Ro 50).
2. Ein Ende `Displacement` 0, 0, 0; anderes Ende `Displacement` x = 0, y = 0, z frei; Verdrehung um z an einem Ende sperren (`Fixed Rotation`, nur RotZ).
3. Kraft 1000 N in Richtung −z am freien Ende.
4. `Eigenvalue Buckling` aus der Toolbox auf `Solution` der statischen Analyse ziehen, `Max Modes to Find: 3`, lösen.
5. Halbmodell: Linie 2000 mm. Ende mit der Kraft wie oben (x = 0, y = 0, 1000 N), am anderen Ende Symmetrie (`Symmetry Region` am Endpunkt, Normale z) und Verdrehung um z gesperrt.
6. Archiv `Rohr_lang.wbpz` (ganzes Modell, ohne Ergebnisse).

| Form | Lastfaktor ganzes Rohr | Euler | Lastfaktor Halbmodell |
|---|---|---|---|
| 1 | | 171,7 | |
| 2 | | 686,8 | |
| 3 | | 1545 | |

Bild: `P5_S6_Formen.png` (Form 1 bis 3 nebeneinander oder drei Bilder)

---

## G Kragarm (Zusatzübung, nur wenn Zeit)

P4-Lösung ESZ Übung 2 öffnen, `Element Size: 1 mm`, lösen.

| Größe | Nachrechnung | ANSYS |
|---|---|---|
| größte Gesamtverformung | 3,367 mm | |
| Lagerkraft y | 3000 N | |
| Maximum Ober-/Unterseite neben der Einspannung | 78,42 MPa | |
| Maximum Ecke Einspannung | 160,4 MPa | |
| Maximum Kraftangriffspunkt | 545,4 MPa | |

- [ ] Legende: nur der zweite Wert von oben änderbar? ja / nein
- [ ] `Named Legends`: Grenzen über das Maximum hinaus setzbar? ja / nein, wie: ______________
- [ ] `Image to File`: Haken bei `Current Graphics Display` von Anfang an? ja / nein

Netz zurück auf 5 mm, `Clear Generated Data`, Archiv `Uebung-02.wbpz`.

---

## Bildschirmfotos für die Seiten (nur wenn Zeit)

- [ ] `Share Topology` in SpaceClaim
- [ ] `Contact Region` mit Detailfenster und `Initial Information`
- [ ] `Bolt Pretension` mit `Tabular Data`
- [ ] Reiter `Result` mit Maßstab und `Edges`
- [ ] Fenster `Image to File Preferences`

## Danach

Archive (`Flanschrohr.wbpz`, `Rohr_lang.wbpz`, `Uebung-02.wbpz`), Bilder und dieses Blatt (oder Foto) nach `02_Projekte/FEM_Strukturmechanik/dokumente/P5_Pool/`. Claude trägt alles in die Seiten ein.
