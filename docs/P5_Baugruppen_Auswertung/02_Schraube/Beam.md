---
icon: material/numeric-4-circle-outline
hide:
  - toc
sektion: Schrauben
title: Stufe 4, Schraube als Balken
order: 150
kurz: Die Schraube durch einen Balken ersetzen und vergleichen
thumb: images/Modellklassen.excalidraw.png
typ: uebung
---

# :material-numeric-4-circle-outline: Stufe 4: Schraube als Balken

Bisher war die Schraube ein Volumenkörper mit Kontakten (Modellklasse III). In großen Baugruppen mit vielen Schrauben ist das zu teuer. Dann ersetzt man die Schraube durch einen Balken (`Beam`), der Kopfauflage und Mutterauflage verbindet (Modellklasse II, siehe [Schrauben berechnen](Schraube.md#vier-arten-eine-schraube-zu-modellieren)).

!!! info "Kontakt oder Verbindung?"
    - Kontakt: zwischen zwei Flächen, die beide im Modell sind. Mechanical prüft an jeder Stelle, ob sie drücken, abheben oder gleiten.
    - Verbindung: ersetzt ein Bauteil, das nicht im Modell ist. Sie koppelt zwei Stellen über eine Linie oder einen Punkt und überträgt nur Kräfte und Momente.
    - Hier ersetzt ein Balken (`Beam`) die Schraube. Die Trennfuge behält ihren Kontakt.
    - Weitere Verbindungen unter `Connections`: Gelenk (`Joint`) statt Bolzen und Lager, wie die Dummies in [Praktikum 2](../../P2_Geometrie_Randbedingungen/02_Lagerungen/Uebung-4.md), oder Feder (`Spring`) statt eines Gummilagers.

!!! bug "ENTWURF: Klickweg ungeprüft"
    - Klickweg aus der ANSYS-Hilfe 2025 R2, im Programm noch nicht geprüft, besonders die Vorspannung am Balken.
    - Werte und Rechenzeit kommen aus dem Pool.

Ausgangspunkt ist das Modell aus Stufe 3 mit 4 MPa.

## 1. Schraube ersetzen

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Schraube durch einen Balken ersetzen (Beam)">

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

- Der Radius 4,3 mm ergibt den Spannungsquerschnitt der M10 von 58 mm². Damit ist der Balken so steif wie der Schaft.
- Die Ringflächen sind in der Geometrie schon abgeteilt. Sie sind so groß wie Kopf und Mutter. Würde man den Lochrand nehmen, dann käme die Kraft an der falschen Stelle in den Flansch.

## 2. Balken vorspannen

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Balken vorspannen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Bolt Pretension am Balken</p>
    <p><code>Rechtsklick Strukturbaum Static Structural → Insert → Bolt Pretension</code>, <code>Detailfenster → Scoping Method: Geometry Selection</code>, den Balken unter <code>Connections</code> wählen</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Lastschritte wie in Stufe 3</p>
    <p>Schritt 1 <code>Load</code> mit 29600 N, Schritt 2 <code>Lock</code></p>
  </div>

</div>

<!-- ENTWURF: Im Pool prüfen, wie die Vorspannung am Beam gewählt wird (Geometrie oder Verbindung) und ob der Probe Bolt Pretension dafür Working Load liefert; sonst Probe Beam. -->

## 3. Vergleichen

Rechnen und die Werte in die [Tabelle](../01_Verbindungen/Flanschrohr.md#so-arbeiten-sie-in-jeder-stufe) eintragen, dazu die Rechenzeit aus Stufe 3 und 4.

### Was liefert der Balken genauso gut wie die Volumenschraube?

<div class="multiple-choice-question" data-correct="A" data-points="5" data-attempts="2" data-hints="Vergleichen Sie Schraubenkraft, Spalt und die Spannung am Loch aus Stufe 3 und 4.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5b1_a" name="p5b1">
      <label for="p5b1_a">Die Schraubenkraft und ob die Fuge aufgeht</label>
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

## Welcher Weg passt?

Nach Stufe 0 bis 4 kennen Sie gemeinsame Topologie, Kontakt und Verbindung. Zum Nachschlagen:

- Wenn die Bauteile verschweißt oder verklebt sind, dann gemeinsame Topologie oder Kontakt mit Verbund.
- Wenn die Fuge aufgehen oder gleiten kann und genau das für das Ergebnis zählt, dann Kontakt mit einer Kontaktart, die das zulässt. Welche es gibt, steht auf der Seite [Kontaktarten](../01_Verbindungen/Kontakte.md).
- Wenn nur zählt, wie sich die Bauteile gegeneinander bewegen (Drehgelenk, Führung), dann ein Gelenk (`Joint`).
- Wenn eine Schraube nur Kräfte übertragen soll und ihre Umgebung nicht interessiert, dann ein Balken (`Beam`).

<div class="solution-images" markdown="1">

**Balken oder Volumenkörper?**

| | Volumenschraube (Stufe 3) | Balken (Stufe 4) |
|---|---|---|
| Schraubenkraft | ja | ja, ähnlich |
| Klaffen der Fuge | ja | ja |
| Spannung am Loch und unter dem Kopf | ja | nein, der Balken verteilt die Kraft nicht wie ein Kopf |
| Rechenzeit | länger | kürzer |

- Wenn die Kräfte gefragt sind, dann reicht der Balken.
- Wenn der Flansch nahe der Schraube interessiert, dann die Schraube als Volumenkörper modellieren.

<!-- ENTWURF: Werte und Rechenzeiten aus dem Pool ergänzen. -->

</div>
