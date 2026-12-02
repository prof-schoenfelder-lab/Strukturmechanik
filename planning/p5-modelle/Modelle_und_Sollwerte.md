---
tags: [fem_strukturmechanik, praktikum5]
status: aktiv
date: 2026-11-24
---

# P5: Modelle bauen und Sollwerte rechnen

Stand: 2026-11-30

Gehört zu [[Praktikum_5_erstellen|SM-16 Praktikum 5 erstellen und das Thema in termine.json eintragen]] und [[P5_Modelle_und_Sollwerte_im_Pool|SM-46 Praktikum 5: Flanschrohr, langes Rohr und Kragarm in ANSYS bauen und die Sollwerte im Pool rechnen]], Projekt [[FEM_Strukturmechanik]]. Aufbau und Stufen: [[P5_Konzept_Flanschrohr]]. Stoff und Belege: [[P5_Recherche]].

> [!abstract] Worum es geht
> Seit 30.11. baut Praktikum 5 auf einem Beispiel auf: einem Rohr mit verschraubtem Längsflansch, gerechnet als Viertelmodell, das die Studierenden in Stufen ausprobieren. Diese Notiz ist die Liste für ANSYS: je Modell die Schritte und eine Tabelle zum Ausfüllen. Die Seiten im Zweig `entwurf/p5` sind noch nicht umgebaut; die Klickwege der Stufen stammen aus den Entwurfsseiten (ANSYS-Hilfe 2025 R2, im Programm ungeprüft).

![Skizze](P5_Flanschrohr_Viertel.png)

| Teil | Modell | wofür | Archiv, das entsteht | Dauer (geschätzt) |
|---|---|---|---|---|
| A | Kragarm aus P4 (ESZ Übung 2) | Zusatzübung Singularitäten, Fragen zur Legende | `Uebung-02.wbpz` | 15 Minuten |
| B | Flanschrohr, Viertel mit einer Schraube M10 | Stufe 0 bis 5 | `Flanschrohr.wbpz` | 90 Minuten |
| C | langes Rohr Ø 100 × 4, 4 m | Stufe 6 Beulen | `Rohr-Beulen.wbpz` | 20 Minuten |

- Sollwerte für die Kursseite kommen nur aus 2025 R2 im Pool.
- Wo ein Knopf anders heißt oder woanders liegt: bitte notieren.
- Entfallen seit 30.11.: Inbus mit Kontakt (früher Teil B) und zwei Platten mit M10 (früher Teil C); Stufe 0 bis 3 am Flanschrohr zeigen dasselbe. Die STEP-Datei der Platten bleibt in `simulation/p5_schraube/` liegen.

## Teil A: Kragarm (Zusatzübung)

1. Lösung von P4, ESZ Übung 2 öffnen (Kragarm 500 × 60 mm, Dicke 30 mm, Aluminium, 3000 N am Eckpunkt oben rechts).
2. `Mesh → Element Size: 1 mm`, lösen.
3. `Force Reaction` am `Fixed Support` einfügen und auswerten.
4. Bei der Vergleichsspannung Rechtsklick ins Grafikfenster, `Create Local Max Probes`. Werte und Orte ablesen.
5. Legende ausprobieren (Fragen unten).
6. `Home → Images → Image to File`: steht der Haken bei `Current Graphics Display` von Anfang an? Ein Bild mit 4:1 und weißem Hintergrund speichern.
7. Netz zurück auf 5 mm, Ergebnisse löschen (`Clear Generated Data`), als `Uebung-02.wbpz` archivieren.

| Größe | eigene Nachrechnung ohne ANSYS | ANSYS 2025 R2 |
|---|---|---|
| größte Gesamtverformung bei 1 mm | 3,367 mm | |
| Lagerkraft in y | 3000 N | |
| Zahl der lokalen Maxima über 1 MPa | 5 | |
| Maximum am Kraftangriffspunkt, 1 mm | 545,4 MPa | |
| Maximum an den Ecken der Einspannung, 1 mm | 160,4 MPa | |
| Maximum an Ober- und Unterseite neben der Einspannung, 1 mm | 78,42 MPa bei x = 20 mm | |
| dasselbe bei 5 mm (Stand der P4-Lösung) | 109,1, 108,1 und 78,51 MPa | |

- Die Fragen fragen nach dem dritten Wert (78,4 MPa ± 1,5) und nach der Sicherheit gegen eine Dehngrenze von 240 MPa (3,06 ± 0,1).
- Die Nachrechnung traf in P4 die größte Verformung dieser Übung nur auf 0,45 % (3,3612 statt 3,3462 mm bei 5 mm), die Spitzen können also abweichen.

**Legende, drei Fragen** (gelten auch für den Vergleich der Stufen am Flanschrohr):

- Lässt sich der oberste Wert der Legende ändern, oder nur der zweite von oben?
- Wenn der zweite Wert auf 80 MPa steht: Bleibt das oberste Band rot und reicht bis zum Maximum?
- `Named Legends → New`, dann bei einem zweiten Ergebnis auswählen: Übernimmt Mechanical die Grenzen? Lassen sich Grenzen über das Maximum hinaus setzen?

## Teil B: Flanschrohr (Stufe 0 bis 5)

**Geometrie** als STEP-Datei: `planning/p5-modelle/Flanschrohr_Viertel.step` (erzeugt mit `flanschrohr_step.py` daneben, Volumen beim Zurücklesen geprüft; in ANSYS noch nicht geöffnet). Maße in mm:

- Rohrachse = z-Achse, Trennfuge = Ebene y = 0, Symmetrieebenen x = 0 und z = 0
- Rohr außen 100, Wand 4, im Viertel z von 0 bis 100 (ganzes Rohr 200 lang, vier Schrauben)
- Flansch je Halbschale 8 dick, x von 48 bis 85 (35 über die Wand), Bohrung 11
- Schraube M10 bei x = 67,5, z = 50: Schaft 10 (y von −8 bis 8), Kopf 16 × 7, Mutter 16 × 8, ein Körper ohne Gewinde
- drei Körper: obere Halbschale, untere Halbschale, Schraube

**Grundmodell** (gilt für alle Stufen):

1. STEP in SpaceClaim importieren, die drei Körper in eine Komponente.
2. Material `Structural Steel` für alle Körper, Netz global 2 mm (zwei Elemente über die Wand).
3. Symmetrie: `Symmetry` mit `Symmetry Region` auf den Schnittflächen x = 0 (beide Halbschalen) und z = 0 (beide Halbschalen und Flansche). Wenn das umständlich ist: `Frictionless Support` auf denselben Flächen, gleiche Wirkung.
4. Lager: `Displacement` y = 0 (x und z frei) am Eckpunkt x = 0, y = −50, z = 0 der unteren Halbschale (Felix 02.12.: Punkt statt Schnittfläche, die Fläche hätte die Aufweitung behindert). Hält beide Halbschalen quer zur Fuge, soll nichts tragen.
5. Innendruck `Pressure` auf den Innenflächen beider Halbschalen.
6. Schraubenkraft für alle Stufen gleich ablesen: Schnittfläche durch den Schaft bei y = 0 (`Construction Geometry → Surface`), darauf `Probe → Force Reaction` mit `Location Method: Surface`. Bitte prüfen, ob das so geht; sonst ab Stufe 2 `Force Reaction` am Kontakt der Kopfauflage.

**Stufen** (je Stufe in die Tabelle: Schraubenkraft, Status und größter Spalt der Trennfuge, größte Vergleichsspannung mit Ort, Rechenzeit, Meldungen):

| Stufe | was eingestellt wird | Druck |
|---|---|---|
| 0a | `Share Topology` = `Share` in SpaceClaim, keine Kontakte | 4 MPa |
| 0b | `Share Topology` = `None`; notieren, welche Kontakte Mechanical anlegt (Zahl, Flächen, `Type`), auch ob Schaft und Bohrung (0,5 mm Spiel) einen Kontakt bekommen | 4 MPa |
| 1 | Flansch an Flansch `Frictional` 0,12, alle anderen Kontakte `Bonded` | 4 und 10 MPa |
| 2 | dazu Kopfauflage `Frictional` 0,12, Mutter `Bonded`, Kontakt Schaft an Bohrung löschen (falls vorhanden); keine Vorspannung | 4 und 10 MPa |
| 2 Fehlversuch | auch die Mutter `Frictional`: erwartet Abbruch mit Starrkörperbewegung, Meldung wörtlich notieren | 4 MPa |
| 3 | wie 2, dazu zwei Lastschritte: `Bolt Pretension` auf der Mantelfläche des Schafts, Schritt 1 `Load` 29600 N, Schritt 2 `Lock`; Druck erst in Schritt 2 | 4 und 10 MPa |
| 3 Verlauf | wie 3, Druck in Schritt 2 als Rampe 0 bis 10 MPa mit mindestens 20 Unterschritten; `Working Load` über der Zeit als Tabelle exportieren (zeigt den Knick beim Klaffen) | 0 bis 10 MPa |
| 4 | Schraube unterdrücken, `Beam`-Verbindung von der Ringfläche unter dem Kopf (oberer Flansch) zur Ringfläche unter der Mutter (unterer Flansch), beide `Deformable`; die Ringe 11 bis 16 sind seit 30.11. in der STEP-Datei als eigene Flächen abgeteilt. Radius 4,3 mm (Spannungsquerschnitt 58 mm²), Stahl; `Bolt Pretension` auf den Beam, sonst wie 3. Klickweg bitte notieren | 4 und 10 MPa |
| 5 | Stand von 3; die Halbschalen auf `Gray Cast Iron` (Bibliothek `General Materials`) stellen, Schraube Stahl lassen; von Mises und 1. Hauptspannung (`Maximum Principal Stress`), lokale Maxima, Netz an der Bohrung 2 mm und 1 mm | 4 MPa |

**Erwartung aus der Handrechnung** (nicht ANSYS, Formeln im Konzept):

| Größe | Erwartung | ANSYS 2025 R2 |
|---|---|---|
| Last je Schraube aus dem Druck, 4 MPa | 18,4 kN | |
| Last je Schraube aus dem Druck, 10 MPa | 46 kN | |
| Lagerkraft y am Lager „y = 0“ | etwa 0 | |
| Schraubenkraft 0a und 0b, 4 MPa | klein gegen 18,4 kN | |
| Schraubenkraft 1 und 2, 4 MPa | mindestens 18,4 kN (Fuge klafft ohne Vorspannung) | |
| Schraubenkraft 1 und 2, 10 MPa | mindestens 46 kN | |
| Schraubenkraft 3, nach Schritt 1 | 29,6 kN (eingetragen) | |
| Schraubenkraft 3, 4 MPa | wenig über 29,6 kN, Fuge zu | |
| Schraubenkraft 3, 10 MPa | mindestens 46 kN, Fuge klafft | |
| Druck, bei dem die Fuge klafft (Stufe 3 Verlauf) | etwa 6,4 bis 8 MPa | |
| Schraubenkraft 4 (Beam) gegen 3 | ähnlich | |
| Rechenzeit 3 gegen 4 | 4 deutlich kürzer | |
| Umfangsspannung im Rohr weit weg vom Flansch | 46 MPa (4 MPa), 115 MPa (10 MPa) | |

- Bei 10 MPa liegt die Nennspannung in der Schraube bei 46 kN / 58 mm² ≈ 790 MPa, über der Dehngrenze 640 MPa der Festigkeitsklasse 8.8. Gewollt: Klafft die Fuge, ist die Verbindung überlastet; das Farbbild der linearen Rechnung zeigt es nur, wenn man nachrechnet.
- Die Hebelwirkung des Flanschs (Schraube 17,5 mm neben der Wand) erhöht die Schraubenkraft gegenüber der Handrechnung. Wie viel, zeigt erst ANSYS.

**Fehlvarianten für den Lösungsblock** (aus dem Platten-Beispiel übernommen), jeweils Schraubenkraft bei 4 MPa:

| Variante | Schraubenkraft |
|---|---|
| Vorspannung, aber alle Kontakte `Bonded` | |
| in Schritt 2 `Load` statt `Lock` | |
| Vorspannung und Druck im selben Schritt | |

**Archiv `Flanschrohr.wbpz`:** Stand nach Schritt 1 bis 5 des Grundmodells mit `Share Topology` = `Share` (Stufe 0a), ohne Ergebnisse. Alles Weitere klicken die Studierenden selbst. Bilder (`Image to File`, 4:1, weiß): Vergleichsspannung Stufe 0b und 3 mit gleicher Skala, Kontaktstatus der Trennfuge bei 4 und 10 MPa, Verformung im wahren Maßstab und überhöht bei 10 MPa.

## Teil C: langes Rohr (Stufe 6 Beulen)

Rohr Ø 100 × 4, 4000 mm lang, `Structural Steel` (E = 200 GPa), beidseits gelenkig gelagert, Druckkraft 1 kN in Längsrichtung. Als Balken (Linienkörper mit Rohrquerschnitt) rechnen, das ist schnell; als Volumen wäre das Netz bei 4 mm Wand zu groß.

1. Linienkörper 4000 mm in SpaceClaim oder DesignModeler, Querschnitt Rohr (außen 100, Wand 4).
2. `Static Structural`: ein Ende `Simply Supported` (oder `Displacement` 0 in x, y, z), anderes Ende `Displacement` 0 in x und y, Kraft 1000 N in −z.
3. `Eigenvalue Buckling` an `Static Structural` anhängen, sechs Beulformen.
4. Lastfaktor der ersten Form ablesen.
5. Halbmodell mit Symmetrie in der Mitte (2000 mm, `Symmetry` am Schnitt): Welche Beulformen fehlen jetzt?

| Größe | Erwartung (Euler) | ANSYS 2025 R2 |
|---|---|---|
| Lastfaktor 1. Form (= Knicklast in kN) | 171,7 | |
| Lastfaktor 2. Form | 686,8 (vierfach) | |
| Spannung bei der Knicklast | 142 MPa, unter der Streckgrenze 250 MPa, Euler gilt | |
| Halbmodell: 1. Form | gleich, die halbe Sinuswelle ist symmetrisch zur Mitte | |
| Halbmodell: 2. Form | fehlt, die ganze Sinuswelle ist nicht symmetrisch zur Mitte | |

- Euler: F = π² · E · I / L² mit I = 1,392 · 10⁶ mm⁴ (Flächenträgheitsmoment), L = 4000 mm (Knicklänge), E = 200 000 MPa; Schlankheit L / i = 4000 / 34 = 118 (i: Trägheitsradius 34 mm).
- Berichtigung zum Konzept vom 30.11.: Die erste Euler-Form des gelenkig gelagerten Stabs ist symmetrisch zur Mitte und bleibt im Halbmodell erhalten; es fehlen die antisymmetrischen Formen (2., 4., …).

## Teil D: Bildschirmfotos für die Seiten

Nur wenn Zeit bleibt, die Seiten funktionieren auch ohne.

- `Share Topology` in SpaceClaim (Stufe 0a)
- `Contact Region` im Strukturbaum mit Detailfenster und Tabelle `Initial Information` (Stufe 0b)
- `Bolt Pretension` mit `Tabular Data` (Load, Lock) (Stufe 3)
- `Beam`-Verbindung mit Detailfenster (Stufe 4)
- Reiter `Result` mit Maßstab und `Edges` (Seite Ergebnisse prüfen)
- Fenster `Image to File Preferences` ohne Haken (Seite Bilder speichern)

## Wohin mit den Ergebnissen

- Werte in die Tabellen oben eintragen oder als Foto nach `01_Inbox/` legen.
- Archive und Bilder nach `dokumente/` legen. Claude trägt die Werte in die Seiten ein, legt die Archive ins Kurs-Repo und entfernt die Entwurfskästen.
- Danach: `answers.json` aufs Backend, `backend/app.py` mit Praktikum 5 in der Dashboard-Liste, dann der Zweig nach `main`.

## Möglich: Vorarbeit auf dem Windows-PC

Wie bei P2 und P3 kann eine Claude-Sitzung auf dem Windows-PC Teil B und C in ANSYS 2024 R2 vorbauen und die Klickwege prüfen ([[P3_Klicktest_Windows]] als Vorbild, Einrichten und Zugriff wie dort in Teil 1 und 2). Im Pool bleibt dann: Archive in 2025 R2 öffnen, lösen, Werte ablesen. Teil A geht ohne Vorarbeit.

~~~text
Du arbeitest auf einem Windows-PC mit ANSYS 2024 R2 und steuerst ANSYS per Computer use. Aufgabe: für Praktikum 5 des Kurses "Angewandte FEM in der Strukturmechanik" zwei Modelle bauen, Klickwege prüfen und vorläufige Werte rechnen.
Arbeitsordner ist das Kurs-Repo, Zweig entwurf/p5 (vorher: git fetch, git switch entwurf/p5). Geometrie: planning/p5-modelle/Flanschrohr_Viertel.step. Die Liste mit allen Schritten und Tabellen steht in planning/p5-modelle/Modelle_und_Sollwerte.md (Teil B Flanschrohr, Teil C langes Rohr); arbeite sie der Reihe nach ab.

Modell 1, Flanschrohr (Teil B):
- STEP in SpaceClaim importieren, drei Körper in eine Komponente, Grundmodell wie in Teil B (Material, Netz 2 mm, Symmetrie auf x = 0 und z = 0, Displacement y = 0 an der Schnittfläche x = 0 der unteren Halbschale, Innendruck)
- diesen Stand mit Share Topology = Share als C:\P5_Modelle\Flanschrohr.wbpz archivieren
- dann die Stufen 0a bis 5 der Tabelle rechnen und je Stufe festhalten: Schraubenkraft, Status und größter Spalt der Trennfuge, größte Vergleichsspannung mit Ort, Rechenzeit, Meldungen
- die drei Fehlvarianten rechnen

Modell 2, langes Rohr (Teil C): Linienkörper 4000 mm, Rohrquerschnitt 100 x 4, Eigenvalue Buckling wie beschrieben, ganzes Modell und Halbmodell; als C:\P5_Modelle\Rohr-Beulen.wbpz archivieren.

Feste Regeln:
- Nur ANSYS 2024 R2 verwenden (2025 R2 rechnet auf diesem PC nicht). Die Werte sind vorläufig, Sollwerte kommen später aus 2025 R2.
- Computer use nur in ANSYS Workbench, SpaceClaim, Mechanical und Engineering Data. Erscheint ein Fenster von Windows, Sophos, der Lizenz oder ein Update: anhalten und Felix fragen.
- Speichern nur in C:\P5_Modelle\ und im Repo unter planning/p5-modelle/. Git nur im Zweig entwurf/p5, kein Push auf main.
- Nichts erfinden: Heißt ein Knopf anders oder fehlt er, den naheliegenden Weg nehmen und festhalten (Stufe, Schritt, was in der Liste steht, was ANSYS zeigt, was du getan hast).
- Flächen in Mechanical über Named Selections auswählen, kein Drag and Drop. Bilder nur über den Export von ANSYS (Image to File), keine Bildschirmfotos mit dem Rand von Computer use.

Ergebnis: Bericht planning/p5-modelle/Bericht.md im Zweig entwurf/p5 mit den Werten, den Abweichungen der Klickwege je Stufe und den offenen Fragen; die beiden Archive in C:\P5_Modelle\.
~~~
