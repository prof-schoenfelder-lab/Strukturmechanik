---
icon: material/vector-line
hide:
  - toc
sektion: Schrauben
title: Schraube als Balken
order: 150
kurz: Die Schraube durch einen Balken ersetzen und vergleichen
thumb: images/Kachel_Balken.excalidraw.png
typ: uebung
---

# :material-vector-line: Schraube als Balken

Bisher war die Schraube ein Volumenkörper mit Kontakten (Modellklasse III). In großen Baugruppen mit vielen Schrauben ist das zu teuer. Dann ersetzt man die Schraube durch einen Balken (`Beam`), der Kopfauflage und Mutterauflage verbindet (Modellklasse II, siehe [Schrauben berechnen](Schraube.md#vier-arten-eine-schraube-zu-modellieren)).

!!! info "Kontakt oder Verbindung?"
    - Kontakt: zwischen zwei Flächen, die beide im Modell sind. Mechanical prüft an jeder Stelle, ob sie drücken, abheben oder gleiten.
    - Verbindung: ersetzt ein Bauteil, das nicht im Modell ist. Sie koppelt zwei Stellen über eine Linie oder einen Punkt und überträgt nur Kräfte und Momente.
    - Hier ersetzt ein Balken (`Beam`) die Schraube. Die Trennfuge behält ihren Kontakt.
    - Weitere Verbindungen unter `Connections`: Gelenk (`Joint`) statt Bolzen und Lager, wie die Dummies in [Praktikum 2](../../P2_Geometrie_Randbedingungen/02_Lagerungen/Uebung-4.md), oder Feder (`Spring`) statt eines Gummilagers.

Ausgangspunkt ist das Modell „Schraube vorgespannt“ mit 4 MPa bei Zeit 2 und 8 MPa bei Zeit 3.

## 1. Schraube ersetzen

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Schraube durch einen Balken ersetzen (Beam)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Ringflächen abteilen (Imprint)</p>
    <p>Die Schraube ist noch im Modell. <code>Rechtsklick Geometry → Edit Geometry in SpaceClaim</code>, dann <code>Reiter Prepare → Imprint</code>. SpaceClaim markiert die Kanten, an denen Kopf und Mutter auf den Flanschen aufliegen. Mit dem grünen Haken (<code>Complete</code>) übernehmen und SpaceClaim schließen.</p>
    <p>In Mechanical <code>Reiter Home → Update Geometry from Source</code>, dann neu vernetzen. Jetzt hat jeder Flansch unter Kopf und Mutter eine eigene Ringfläche.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schraube unterdrücken</p>
    <p>Den Körper der Schraube unter <code>Geometry</code> auswählen, <code>Rechtsklick → Suppress Body</code>. Ihre Kontakte und die <code>Bolt Pretension</code> werden damit ebenfalls unterdrückt.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Balken einfügen</p>
    <p><code>Rechtsklick Strukturbaum Connections → Insert → Beam</code>, <code>Detailfenster → Material: Structural Steel</code>, <code>Radius: 4,3 mm</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kopfseite</p>
    <p><code>Reference → Scope</code>: die Ringfläche unter dem Kopf auf dem oberen Flansch, <code>Behavior: Deformable</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Mutterseite</p>
    <p><code>Mobile → Scope</code>: die Ringfläche unter der Mutter auf dem unteren Flansch, <code>Behavior: Deformable</code></p>
  </div>

</div>

- Der Radius 4,3 mm ergibt den Spannungsquerschnitt der M10 von 58 mm². Der Schaft der Volumenschraube ist dagegen glatt und 10 mm dick (78,5 mm²).
- Die Ringflächen sind so groß wie die Auflage von Kopf und Mutter. Wenn `Imprint` fehlt, dann gibt es sie nicht, und der Balken hängt an der ganzen Oberseite des Flanschs. Das Ergebnis ist dann falsch (Vergleich unten).
- Würde man den Lochrand nehmen, dann käme die Kraft an der falschen Stelle in den Flansch.

## 2. Balken vorspannen

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Balken vorspannen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Bolt Pretension am Balken</p>
    <p><code>Rechtsklick Strukturbaum Static Structural → Insert → Bolt Pretension</code>, <code>Detailfenster → Scoping Method: Beam Connection</code>, dann den Balken wählen</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Lastschritte wie bei „Schraube vorgespannt“</p>
    <p>Schritt 1 <code>Load</code> mit 29 600 N, Schritt 2 und 3 <code>Lock</code></p>
  </div>

</div>

## 3. Auswerten und vergleichen

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Kräfte im Balken auswerten">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schraubenkraft</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Probe → Bolt Pretension</code>, <code>Working Load</code> bei Zeit 2 und Zeit 3</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kraft und Biegemoment</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Probe → Beam</code>, den Balken wählen. Der Probe liefert <code>Axial Force</code>, <code>Shear Force</code>, <code>Torque</code> und die Biegemomente an beiden Enden.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spannung an der Rohrinnenwand</p>
    <p>Wie bei „Schraube vorgespannt“: <code>Equivalent Stress</code> mit <code>Detailfenster → Scoping Method: Named Selection</code>, <code>Named Selection: P5 Innenflaeche</code>. In <code>Tabular Data</code> die Zeile für Zeit 2 ablesen, Spalte <code>Maximum</code>.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spalt</p>
    <p>Wie bei „Schraube vorgespannt“: <code>Contact Tool</code> mit <code>Gap</code>, im <code>Worksheet</code> nur die Trennfuge. In <code>Tabular Data</code> die Zeile für Zeit 2 ablesen, Spalte <code>Minimum</code>: Ihr Betrag ist der größte Spalt in der ganzen Fuge.</p>
  </div>

</div>

- Eine Spannung zeigt Mechanical für diesen Balken nicht an. Sie folgt von Hand aus Kraft und Moment.

Rechnen und die Werte notieren, dazu die Rechenzeit mit Volumenschraube und mit Balken.

### Die größte Vergleichsspannung an der Rohrinnenwand in MPa bei 4 MPa (Zeit 2)

<div class="numeric-question" data-answer="205.4" data-tolerance="5" data-points="5" data-attempts="5" data-hints="Equivalent Stress mit Scoping Method Named Selection, Auswahl P5 Innenflaeche. Abgelesen wird in Tabular Data die Zeile für Zeit 2 (4 MPa), Spalte Maximum. Die Volumenschraube ist unterdrückt, der Balken mit Vorspannung trägt.">
</div>

<!-- 14.12.2026 (SM-16, Felix: „Frage auch noch die Schraubkräfte ab“): drei Fragen hinter q0, damit die Fragen-IDs gleich bleiben. Werte aus Felix' Balkenmodell: Working Load 47 840 N bei Zeit 2 und 85 653 N bei Zeit 3 (14.12., am 07.12. waren es 47 245 N), Gap Minimum −0,56388 mm bei 4 MPa und −1,2546 mm bei 8 MPa (14.12.). -->
### Die Schraubenkraft in N bei 4 MPa (Zeit 2)

<div class="numeric-question" data-answer="47840" data-tolerance="1500" data-points="5" data-attempts="5" data-hints="Probe Bolt Pretension am Balken, Working Load in der Zeile für Zeit 2 (4 MPa). Schritt 1 Load mit 29 600 N, Schritt 2 Lock." data-diagnose="29600: Das ist die Vorspannkraft aus Schritt 1. Die Schraubenkraft bei 4 MPa steht in der Zeile für Zeit 2.">
</div>

### Die Schraubenkraft in N bei 8 MPa (Zeit 3)

<div class="numeric-question" data-answer="85653" data-tolerance="2600" data-points="5" data-attempts="5" data-hints="Probe Bolt Pretension am Balken, Working Load in der Zeile für Zeit 3. In Schritt 3 steht die Vorspannung auf Lock und der Druck auf 8 MPa." data-diagnose="47840: Das ist die Zeile für Zeit 2 (4 MPa). Gefragt ist Zeit 3 mit 8 MPa. | 29600: Die Schraubenkraft bleibt bei der Vorspannkraft. In Schritt 3 muss unter Define By Lock stehen, nicht Load.">
</div>

### Der größte Spalt in der Trennfuge in mm bei 4 MPa (Zeit 2)

<div class="numeric-question" data-answer="0.56" data-tolerance="0.03" data-points="5" data-attempts="5" data-hints="Contact Tool nur an der Trennfuge, darin Gap. In Tabular Data die Zeile für Zeit 2 (4 MPa), Spalte Minimum. Der Wert ist negativ, gefragt ist der Betrag." data-diagnose="0: Das ist das Maximum, dort ist die Fuge zu. Der Spalt steht negativ in der Spalte Minimum.">
</div>

<div class="solution-images" markdown="1">

**Der letzte Vergleich bei 4 MPa: Schraubenkraft, Spalt und Spannung an der Rohrinnenwand**

| Rechnung | Trennfuge | Schraube | Schraubenkraft | größter Spalt | Spannung Rohrinnenwand |
|---|---|---|---|---|---|
| Ein Stück | ein Körper | keine | nicht ablesbar | 0 | 66,2 MPa |
| Alles verklebt | `Bonded` (Verbund) | Volumenkörper | 19 N | 0 | 66,3 MPa |
| Fuge mit Reibung | `Frictional` (Reibung), 0,12 | Volumenkörper | 37 273 N | 0,58 mm | 215 MPa |
| Schraube vorgespannt | `Frictional` (Reibung), 0,12 | Volumenkörper, vorgespannt | 45 046 N | 0,56 mm | 207 MPa |
| **Schraube als Balken** | **`Frictional` (Reibung), 0,12** | **Balken, vorgespannt** | **47 840 N** | **0,56 mm** | **205 MPa** |

- Mit dem Balken liegt die Spannung an der Rohrinnenwand so hoch wie mit der Volumenschraube: 205 statt 207 MPa.
- Wenn der Balken an der ganzen Oberseite des Flanschs hängt statt am Ring, dann drückt er die Fuge auch direkt an der Rohrwand zu: nur noch 64 MPa an der Rohrinnenwand.

</div>

### Was liefert auch der Balken?

<div class="multiple-choice-question" data-correct="A" data-points="5" data-attempts="2" data-hints="Vergleichen Sie Schraubenkraft und Spannung an der Rohrinnenwand mit Volumenschraube und mit Balken.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5b1_a" name="p5b1">
      <label for="p5b1_a">Die Schraubenkraft, auf wenige Prozent genau</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5b1_b" name="p5b1">
      <label for="p5b1_b">Die Spannung im Flansch direkt am Loch</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5b1_c" name="p5b1">
      <label for="p5b1_c">Die Spannung im Gewinde</label>
    </div>
  </div>
</div>

!!! info "Zusatz: Schraube in einer Gewindebohrung"
    Hier sitzt die Schraube in einer Durchgangsbohrung mit Mutter. Wenn sie stattdessen in ein Gewinde im Bauteil geschraubt ist, dann ändert sich nur die Seite der Mutter. Das Gewinde selbst wird nicht modelliert.

    | | Durchgangsbohrung mit Mutter | Gewindebohrung |
    |---|---|---|
    | Volumenschraube | Mutter liegt auf dem Flansch auf | Mantelfläche des Schafts über die Einschraubtiefe mit `Bonded` (Verbund) an die Wand der Bohrung |
    | Balken | Mutterseite: Auflagefläche der Mutter | Mutterseite: Wand der Gewindebohrung |
    | Vorspannung | auf den Schaft | auf den freien Teil des Schafts, nicht auf die verklebte Fläche |

    - Dafür wird der Schaft an der Fuge geteilt: Der eingeschraubte Teil bekommt den Kontakt, der freie Teil die Vorspannung.
    - Stirnfläche des Schafts und Grund der Bohrung bekommen keinen Kontakt.
    - Wenn die `Bolt Pretension` auf einer Fläche mit `Bonded` (Verbund) liegt, dann kann der Kontakt die Vorspannung blockieren.

## Welcher Weg passt?

Jetzt kennen Sie `Share Topology`, Kontakt und Verbindung. Zum Nachschlagen:

- Wenn die Bauteile verschweißt oder verklebt sind, dann `Share Topology` oder Kontakt mit `Bonded` (Verbund).
- Wenn die Fuge aufgehen oder gleiten kann und genau das für das Ergebnis zählt, dann Kontakt mit einer Kontaktart, die das zulässt. Welche es gibt, steht auf der Seite [Kontaktarten](../01_Verbindungen/Verbindungen.md#kontaktarten).
- Wenn nur zählt, wie sich die Bauteile gegeneinander bewegen (Drehgelenk, Führung), dann ein Gelenk (`Joint`).
- Wenn eine Schraube nur Kräfte übertragen soll und ihre Umgebung nicht interessiert, dann ein Balken (`Beam`).

<div class="solution-images" markdown="1">

**Balken oder Volumenkörper?**

| Bei 4 MPa | Volumenschraube | Balken |
|---|---|---|
| Schraubenkraft | 45 046 N | 47 840 N (+6 %) |
| größter Spalt in der Trennfuge | 0,56 mm | 0,56 mm |
| größte Vergleichsspannung an der Rohrinnenwand | 207 MPa | 205 MPa |
| Spannung am Loch und unter dem Kopf | ja | nein, der Balken verteilt die Kraft nicht wie ein Kopf |
| Spannung in der Schraube | Farbbild | nur von Hand aus Kraft und Moment |
| Rechenzeit | etwa gleich | etwa gleich |

- Wenn der Balken an den Ringflächen unter Kopf und Mutter hängt, dann ist er hier gleichwertig zur Volumenschraube: Schraubenkraft 6 % höher (auf der sicheren Seite), Spalt und Spannung an der Rohrinnenwand fast gleich.
- Wenn die Spannung am Loch, unter dem Kopf oder in der Schraube selbst zählt, dann die Schraube als Volumenkörper modellieren.
- Bei einer einzelnen Schraube spart der Balken kaum Rechenzeit. Der Vorteil kommt bei vielen Schrauben, und das Netz der Schraube entfällt.

</div>
