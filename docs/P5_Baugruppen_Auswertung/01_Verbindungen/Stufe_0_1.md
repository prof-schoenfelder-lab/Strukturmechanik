---
icon: material/numeric-0-circle-outline
hide:
  - toc
sektion: Verbindungen und Kontakte
title: Stufe 0 und 1, Kontakte
order: 50
kurz: Erst ein Stück, dann verklebt, dann lose: wann trägt die Schraube?
thumb: images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-numeric-0-circle-outline: Stufe 0 und 1: Kontakte ausprobieren

Sie starten so, wie Sie es aus den bisherigen Praktika kennen, und lösen die Verbindungen dann Schritt für Schritt. Nach jeder Stufe tragen Sie die drei Werte in die [Tabelle](Flanschrohr.md#so-arbeiten-sie-in-jeder-stufe) ein.

!!! bug "ENTWURF: im Pool zu prüfen"
    - Klickweg `Share Topology` in SpaceClaim 2025 R2
    - ob Mechanical beim Import auch zwischen Schaft und Loch (0,5 mm Spiel) einen Kontakt anlegt

## Stufe 0a: ein Stück (gemeinsame Topologie)

Im Archiv ist die gemeinsame Topologie eingeschaltet, wie in den bisherigen Praktika. So sehen Sie nach, wo sie eingestellt ist:

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Gemeinsame Topologie in SpaceClaim ein- und ausschalten">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">SpaceClaim öffnen</p>
    <p><code>Rechtsklick Geometry → Edit Geometry in SpaceClaim</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Einstellung ansehen</p>
    <p>Im Strukturbaum die oberste Komponente auswählen, im Fenster <code>Properties</code> steht <code>Share Topology: Share</code>. Ausschalten mit <code>None</code>, danach SpaceClaim schließen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">In Mechanical aktualisieren</p>
    <p>Nach jeder Änderung in SpaceClaim: <code>Reiter Home → Update Geometry from Source</code>, dann neu vernetzen.</p>
  </div>

</div>

Mit gemeinsamer Topologie steht unter `Connections` kein Kontakt. Rechnen und die Werte eintragen. Die Schraubenkraft lässt sich ohne Kontakt nicht direkt ablesen: Schätzen Sie sie aus der Spannung im Schaft.

## Stufe 0b: Kontakte vom Import

Jetzt `Share Topology` auf `None` stellen und die Geometrie neu einlesen. Das ist neu:

- Wenn sich zwei Körper an Flächen berühren, dann legt Mechanical dort beim Import selbst einen Kontakt an. Die Kontakte stehen unter `Strukturbaum → Connections → Contacts`.
- Die Kontaktart ist dabei immer Verbund (`Bonded`): Die Flächen sind wie verklebt.

!!! warning "Verbund hält auch auf Zug"
    - Mit Verbund kann eine Fuge weder aufgehen noch gleiten.
    - Wenn die Fuge das in Wirklichkeit kann, dann rechnet das Modell die Baugruppe zu steif.
    - Nach dem Import also jeden Kontakt ansehen und entscheiden, ob Verbund passt.

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Kontakte nach dem Import ansehen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kontakte ansehen</p>
    <p><code>Strukturbaum → Connections → Contacts</code>, jeden Kontakt einmal anklicken: Welche Flächen sind verbunden, welche Kontaktart steht unter <code>Detailfenster → Type</code>?</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kontakte umbenennen</p>
    <p><code>Rechtsklick Strukturbaum Contacts → Rename Based on Definition</code>. Die Namen zeigen dann, welche Körper der Kontakt verbindet.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schraubenkraft messen</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Probe → Force Reaction</code>, <code>Detailfenster → Location Method: Contact Region</code>, den Kontakt zwischen Kopf und oberem Flansch wählen.</p>
  </div>

</div>

### Welche Kontakte hat Mechanical angelegt, und welche Kontaktart haben sie?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Unter Connections, Contacts stehen alle Kontakte. Die Kontaktart steht im Detailfenster unter Type.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k0_a" name="p5k0">
      <label for="p5k0_a">Nur Flansch an Flansch, mit Reibung</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k0_b" name="p5k0">
      <label for="p5k0_b">Flansch an Flansch, Kopf an Flansch und Mutter an Flansch, alle mit Verbund</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k0_c" name="p5k0">
      <label for="p5k0_c">Keine, die muss man selbst anlegen</label>
    </div>
  </div>
</div>

### Die Schraube trägt in Stufe 0a und 0b fast nichts. Warum?

<div class="multiple-choice-question" data-correct="C" data-points="5" data-attempts="2" data-hints="Schraube und Fuge tragen nebeneinander. Welcher Weg ist steifer?">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k0w_a" name="p5k0w">
      <label for="p5k0w_a">Der Innendruck ist zu klein.</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k0w_b" name="p5k0w">
      <label for="p5k0w_b">Die Schraube ist nicht vorgespannt.</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k0w_c" name="p5k0w">
      <label for="p5k0w_c">Die verklebte Fuge ist viel steifer als die Schraube und trägt die Last selbst.</label>
    </div>
  </div>
</div>

## Stufe 1: Trennfuge lösen

Was passiert, wenn die Fuge aufgehen darf? Schreiben Sie Ihre Erwartung auf, bevor Sie rechnen.

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Trennfuge auf Reibung stellen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kontaktart ändern</p>
    <p>Den Kontakt Flansch an Flansch auswählen, <code>Detailfenster → Type: Frictional</code>, <code>Friction Coefficient: 0,12</code>. Kopf und Mutter bleiben verklebt.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spalt auswerten</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Contact Tool</code>, darin <code>Gap</code> und <code>Status</code> einfügen. Wie es geht, steht in <a href="../Umsetzung/">Umsetzung in ANSYS</a>.</p>
  </div>

</div>

- Verformung im wahren Maßstab und überhöht ansehen: Wo geht die Fuge auf?

!!! info "Ihre erste nichtlineare Rechnung"
    - Ob die Fuge Druck überträgt oder aufgeht, hängt von der Last ab. Damit ändert sich die Steifigkeit mit der Last: Die Rechnung ist nichtlinear.
    - Mechanical rechnet deshalb in mehreren Schritten und wiederholt jeden, bis das Gleichgewicht stimmt. Das dauert länger.
    - Kontakt ist eine von drei Ursachen. Die anderen beiden, Fließen und große Verformungen, kommen im [Ausblick](../04_Ausblick/Nichtlinearitaeten.md).

### Welche der Rechnungen ist nichtlinear?

<div class="multiple-choice-question" data-correct="C" data-points="5" data-attempts="2" data-hints="Nichtlinear wird die Rechnung, wenn die Fuge abheben kann. Schauen Sie auf die Zahl der Iterationen im Solver Output.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k1_a" name="p5k1">
      <label for="p5k1_a">Stufe 0a: gemeinsame Topologie</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k1_b" name="p5k1">
      <label for="p5k1_b">Stufe 0b: Kontakte mit Verbund</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k1_c" name="p5k1">
      <label for="p5k1_c">Stufe 1: Trennfuge mit Reibung</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Was die Stufen zeigen**

| Stufe | Schraube | Fuge | Rechnung |
|---|---|---|---|
| 0a, 0b | trägt fast nichts | verklebt, kann nicht aufgehen | linear |
| 1 | trägt | geht unter Last auf | nichtlinear |

- 0a und 0b liefern fast dieselben Zahlen. Der Unterschied: Mit Kontakten lässt sich jede Fuge einzeln ändern.
- Wenn die Fuge aufgehen darf, dann trägt die Schraube. Wie man sie richtig anbindet und vorspannt, zeigt Teil 2 ab [Stufe 2](../02_Schraube/Anbinden.md).

<!-- ENTWURF: Werte und Bild des Spalts aus dem Pool ergänzen. -->

</div>
