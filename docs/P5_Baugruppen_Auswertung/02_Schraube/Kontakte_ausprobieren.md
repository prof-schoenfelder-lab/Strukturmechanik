---
icon: material/numeric-0-circle-outline
hide:
  - toc
sektion: Flanschrohr ausprobieren
title: Stufe 0 bis 2, Kontakte
order: 130
kurz: Erst ein Stück, dann verklebt, dann lose: wann trägt die Schraube?
thumb: images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-numeric-0-circle-outline: Stufe 0 bis 2: Kontakte ausprobieren

Sie starten so, wie Sie es aus den bisherigen Praktika kennen, und lösen die Verbindungen dann Schritt für Schritt. Nach jeder Stufe tragen Sie die drei Werte in die [Tabelle](Flanschrohr.md#so-arbeiten-sie-in-jeder-stufe) ein.

!!! bug "ENTWURF: im Pool zu prüfen"
    - Klickweg `Share Topology` in SpaceClaim 2025 R2
    - ob Mechanical beim Import auch zwischen Schaft und Loch (0,5 mm Spiel) einen Kontakt anlegt
    - ob Stufe 2 mit Reibung an der Mutter wirklich mit Starrkörperbewegung abbricht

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

Jetzt `Share Topology` auf `None` stellen und die Geometrie neu einlesen. Das ist neu: Mechanical legt dort, wo sich die Körper berühren, selbst Kontakte an ([Bauteile verbinden](../01_Verbindungen/Verbindungen.md#was-mechanical-beim-import-tut)).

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
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Contact Tool</code>, darin <code>Gap</code> und <code>Status</code> einfügen. Wie es geht, steht in <a href="../../01_Verbindungen/Umsetzung/">Umsetzung in ANSYS</a>.</p>
  </div>

</div>

- Die Rechnung ist jetzt nichtlinear: Mechanical rechnet in mehreren Schritten, das dauert länger.
- Verformung im wahren Maßstab und überhöht ansehen: Wo geht die Fuge auf?

## Stufe 2: Schraube echt anbinden

Bisher ist der Kopf auf den Flansch geklebt. In Wirklichkeit liegt er nur auf, und der Schaft hat Spiel im Loch.

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Schraube mit Kontakten anbinden">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kopfauflage: Reibung</p>
    <p>Den Kontakt Kopf an Flansch auf <code>Frictional</code>, <code>Friction Coefficient: 0,12</code> stellen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Mutter: Verbund lassen</p>
    <p>Der Verbund hält die Schraube an ihrem Platz, damit sie in der Rechnung nicht wegrutschen kann.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schaft frei</p>
    <p>Wenn Mechanical zwischen Schaft und Loch einen Kontakt angelegt hat: <code>Rechtsklick → Delete</code>. Der Schaft berührt das Loch nicht.</p>
  </div>

</div>

### Ausprobieren: auch die Mutter auf Reibung

Stellen Sie auch den Kontakt Mutter an Flansch auf `Frictional` und rechnen Sie. Lesen Sie die Meldung im Fenster `Messages` und suchen Sie sie in der Tabelle auf der Seite [Meldungen und große Modelle](../04_Ausblick/Alltag.md). Danach die Mutter wieder auf `Bonded`.

### Warum bricht die Rechnung mit Reibung an Kopf und Mutter ab?

<div class="multiple-choice-question" data-correct="A" data-points="5" data-attempts="2" data-hints="Woran hängt die Schraube, wenn Kopf und Mutter nur aufliegen und noch keine Kraft drückt?">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k2_a" name="p5k2">
      <label for="p5k2_a">Die Schraube hat keinen Halt: Ohne Vorspannung liegen Kopf und Mutter lose auf, sie kann seitlich wegrutschen.</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k2_b" name="p5k2">
      <label for="p5k2_b">Die Reibungszahl ist zu klein.</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k2_c" name="p5k2">
      <label for="p5k2_c">Das Netz ist zu grob.</label>
    </div>
  </div>
</div>

### Wann trägt die Schraube in Stufe 2?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Vergleichen Sie Spalt und Schraubenkraft aus Stufe 1 und 2.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k2w_a" name="p5k2w">
      <label for="p5k2w_a">Von Anfang an, die Fuge bleibt zu.</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k2w_b" name="p5k2w">
      <label for="p5k2w_b">Erst wenn die Fuge aufgeht, dann trägt sie die ganze Last.</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k2w_c" name="p5k2w">
      <label for="p5k2w_c">Gar nicht, die Last geht über die Fuge.</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Was die Stufen zeigen**

| Stufe | Schraube | Fuge | Rechnung |
|---|---|---|---|
| 0a, 0b | trägt fast nichts | verklebt, kann nicht aufgehen | linear |
| 1 | trägt | geht unter Last auf | nichtlinear |
| 2 | trägt erst, wenn die Fuge aufgeht | klafft schon bei kleiner Last | nichtlinear |

- 0a und 0b liefern fast dieselben Zahlen. Der Unterschied: Mit Kontakten lässt sich jede Fuge einzeln ändern.
- Ohne Vorspannung klafft die Fuge, sobald Last kommt. Das verhindert in Wirklichkeit die Vorspannung: [Stufe 3](Vorspannung.md).

<!-- ENTWURF: Werte und Bild des Spalts aus dem Pool ergänzen. -->

</div>
