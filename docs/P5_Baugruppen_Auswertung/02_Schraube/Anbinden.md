---
icon: material/numeric-2-circle-outline
hide:
  - toc
sektion: Schrauben
title: Stufe 2, Schraube anbinden
order: 120
kurz: Kopf liegt auf, Schaft hat Spiel: was passiert ohne Vorspannung?
thumb: ../01_Verbindungen/images/Flanschrohr_Viertel.png
typ: uebung
---

# :material-numeric-2-circle-outline: Stufe 2: Schraube echt anbinden

Weiter am Modell aus [Stufe 1](../01_Verbindungen/Stufe_0_1.md): Die Trennfuge hat Reibung, Kopf und Mutter sind noch verklebt. Werte wie gewohnt in die [Tabelle](../01_Verbindungen/Flanschrohr.md#so-arbeiten-sie-in-jeder-stufe) eintragen.

!!! bug "ENTWURF: im Pool zu prüfen"
    - ob die Rechnung mit Reibung an der Mutter wirklich mit Starrkörperbewegung abbricht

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

## Ausprobieren: auch die Mutter auf Reibung

Stellen Sie auch den Kontakt Mutter an Flansch auf `Frictional` und rechnen Sie. Lesen Sie die Meldung im Fenster `Messages` und suchen Sie sie in der Tabelle auf der Seite [Meldungen und große Modelle](../04_Ausblick/Alltag.md). Danach die Mutter wieder auf `Bonded`.

## Warum bricht die Rechnung mit Reibung an Kopf und Mutter ab?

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

## Wann trägt die Schraube in Stufe 2?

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

**Was Stufe 2 zeigt**

- Ohne Vorspannung liegt der Kopf nur auf. Die Fuge klafft, sobald Druck kommt, und erst dann trägt die Schraube, dann aber die ganze Last.
- Mit Reibung an Kopf und Mutter hat die Schraube ohne Vorspannung keinen Halt: Starrkörperbewegung.
- Beides verhindert in Wirklichkeit die Vorspannung: [Stufe 3](Vorspannung.md).

<!-- ENTWURF: Werte und Bild des Spalts aus dem Pool ergänzen. -->

</div>
