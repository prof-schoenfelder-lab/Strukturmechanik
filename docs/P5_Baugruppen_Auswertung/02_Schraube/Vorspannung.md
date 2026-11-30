---
icon: material/numeric-3-circle-outline
hide:
  - toc
sektion: Schrauben
title: Stufe 3, Vorspannung
order: 140
kurz: Schraube vorspannen, dann den Druck aufbringen
thumb: images/Verspannungsschaubild.excalidraw.png
typ: uebung
---

# :material-numeric-3-circle-outline: Stufe 3: Schraube vorspannen

In Stufe 2 klafft die Fuge, sobald Druck kommt. Eine echte Schraube wird beim Anziehen gedehnt und presst die Flansche zusammen. Jetzt spannen Sie die Schraube vor und bringen den Druck erst danach auf. Die Theorie dazu steht in [Schrauben berechnen](Schraube.md).

!!! bug "ENTWURF: Werte fehlen"
    - Die Klickwege stammen aus der ANSYS-Hilfe 2025 R2 und sind im Programm noch nicht geprüft.
    - Alle Kontrollwerte und die Rechenzeit kommen aus dem Pool.

Ausgangspunkt ist das Modell aus [Stufe 2](Anbinden.md): Fuge und Kopfauflage mit Reibung, Mutter verklebt, Schaft frei.

## 1. Zwei Lastschritte anlegen

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Zwei Lastschritte anlegen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Zahl der Lastschritte auf 2 stellen</p>
    <p><code>Strukturbaum → Analysis Settings</code>, dann <code>Detailfenster → Step Controls → Number Of Steps: 2</code></p>
  </div>

</div>

- Schritt 1: nur vorspannen
- Schritt 2: Vorspannung sperren und den Innendruck aufbringen

## 2. Schraube vorspannen

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Schraube vorspannen (Bolt Pretension)">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Bolt Pretension einfügen</p>
    <p>Die Mantelfläche des Schafts auswählen, dann <code>Rechtsklick Strukturbaum Static Structural → Insert → Bolt Pretension</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schritt 1: Vorspannkraft</p>
    <p><code>Detailfenster → Define By: Load</code>, <code>Preload: 29600 N</code>. Im Viertel steckt eine ganze Schraube, also die ganze Vorspannkraft.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schritt 2: sperren</p>
    <p>Im Fenster <code>Tabular Data</code> in der Zeile für Schritt 2 unter <code>Define By</code> den Eintrag <code>Lock</code> wählen.</p>
  </div>

</div>

<!-- ENTWURF: Im Pool prüfen, ob Mechanical Schritt 2 von selbst auf Lock stellt und wo genau Define By je Schritt gewählt wird. -->

!!! info "Warum sperren?"
    - `Load` hält die Schraubenkraft auf dem eingetragenen Wert fest.
    - `Lock` friert die Dehnung der Schraube ein. Erst dann kann die Schraubenkraft unter der Betriebslast steigen.

## 3. Innendruck erst in Schritt 2

<div class="steps" markdown="1" data-kategorie="Belastung" data-titel="Last erst im zweiten Lastschritt aufbringen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Druck je Lastschritt eintragen</p>
    <p>Den Innendruck auswählen, im Fenster <code>Tabular Data</code>: Schritt 1 = 0 MPa, Schritt 2 = 4 MPa</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Zwischenergebnisse speichern</p>
    <p><code>Analysis Settings</code>, Schritt 2 im Fenster <code>Graph</code> anklicken, <code>Detailfenster → Auto Time Stepping: On</code>, <code>Define By: Substeps</code>, <code>Initial Substeps: 10</code>. Dann gibt es Ergebnisse für den Druck in Zehntelschritten.</p>
  </div>

</div>

## 4. Lösen und auswerten

`Solve`. Wegen der Reibkontakte ist die Rechnung nichtlinear.

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Schraubenkraft und Kontaktdruck auswerten">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schraubenkraft</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Probe → Bolt Pretension</code>. <code>Working Load</code> zeigt in Schritt 2 die Kraft in der Schraube. In Schritt 1 steht dort 0, das ist kein Fehler: Dort gilt <code>Adjustment</code>.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kraft über dem Druck</p>
    <p>Im Fenster <code>Graph</code> des Probes läuft <code>Working Load</code> über die Zeit, in Schritt 2 also über dem Druck von 0 bis 4 MPa.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Druck in der Trennfuge</p>
    <p><code>Contact Tool</code>, darin <code>Pressure</code>. Unter <code>Detailfenster → Display Time</code> zwischen Schritt 1 und Schritt 2 wechseln.</p>
  </div>

</div>

## 5. Druck auf 10 MPa

Den Druck in Schritt 2 auf 10 MPa stellen und neu rechnen. Was erwarten Sie für die Kurve der Schraubenkraft?

!!! check "Kontrolle"
    | Größe | Handrechnung | ANSYS |
    |---|---|---|
    | Schraubenkraft nach Schritt 1 | 29,6 kN (eingetragen) | 29,6 kN |
    | Betriebskraft je Schraube bei 4 MPa | 18,4 kN | Wert folgt |
    | Schraubenkraft nach Schritt 2, 4 MPa | Wert folgt | Wert folgt |
    | Druck, bei dem die Fuge klafft | etwa 6 bis 8 MPa | Wert folgt |
    | Schraubenkraft nach Schritt 2, 10 MPa | gut 46 kN | Wert folgt |

<!-- ENTWURF: Erwartung Schritt 2 bei 4 MPa aus dem Kraftverhältnis des Flanschs (nicht das der Platten) erst nach der Pool-Rechnung eintragen. -->

## Verständnis

### Wie viel der Betriebskraft kommt bei 4 MPa in der vorgespannten Schraube an?

<div class="multiple-choice-question" data-correct="C" data-points="5" data-attempts="2" data-hints="Vergleichen Sie Working Load in Schritt 2 mit der Vorspannkraft und der Betriebskraft von 18,4 kN.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5s1_a" name="p5s1">
      <label for="p5s1_a">Die ganze Betriebskraft</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5s1_b" name="p5s1">
      <label for="p5s1_b">Etwa die Hälfte</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5s1_c" name="p5s1">
      <label for="p5s1_c">Nur ein kleiner Teil, der Rest entlastet die Flansche</label>
    </div>
  </div>
</div>

### Was passiert, wenn in Schritt 2 `Load` statt `Lock` steht?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Load hält die Kraft in der Schraube fest, Lock die Dehnung.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5s2_a" name="p5s2">
      <label for="p5s2_a">Die Vorspannung geht verloren</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5s2_b" name="p5s2">
      <label for="p5s2_b">Die Schraubenkraft bleibt bei 29,6 kN, die Zusatzkraft aus dem Betrieb erscheint nicht</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5s2_c" name="p5s2">
      <label for="p5s2_c">Die Rechnung bricht ab</label>
    </div>
  </div>
</div>

### Wie sieht die Schraubenkraft über dem Druck bei 10 MPa aus?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Solange die Fuge zu ist, teilen sich Schraube und Flansch die Last. Was ändert sich, wenn sie aufgeht?">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5s3_a" name="p5s3">
      <label for="p5s3_a">Eine Gerade vom Anfang bis zum Ende</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5s3_b" name="p5s3">
      <label for="p5s3_b">Erst flach, ab dem Klaffen steil: Dann trägt die Schraube jede weitere Last allein</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5s3_c" name="p5s3">
      <label for="p5s3_c">Erst steil, dann flach</label>
    </div>
  </div>
</div>

<div class="solution-images" markdown="1">

**Was Stufe 3 zeigt**

- Solange die Fuge zu ist, bekommt die Schraube nur einen kleinen Teil der Last ab. Das ist das [Verspannungsschaubild](Schraube.md#warum-die-schraube-so-wenig-abbekommt), diesmal aus der FE-Rechnung.
- Wenn die Fuge klafft, dann trägt die Schraube jede weitere Last allein. Bei 10 MPa liegt die Nennspannung in der Schraube über der Dehngrenze von 640 MPa: Die Verbindung ist so nicht haltbar.
- Daraus folgt die Regel: Eine Schraubenverbindung wird so ausgelegt, dass die Fuge im Betrieb nicht klafft.

**Drei typische Fehler und woran man sie erkennt**

| Fehler | Was man sieht |
|---|---|
| Verbund in der Trennfuge gelassen | Die Schraubenkraft ändert sich unter dem Druck fast nicht, die Fuge bleibt überall zu |
| in Schritt 2 `Load` statt `Lock` | Die Schraubenkraft bleibt genau bei 29,6 kN |
| Vorspannung und Druck im selben Lastschritt | Die Schraubenkraft passt nicht zum Verspannungsschaubild |

<!-- ENTWURF: Bilder aus dem Pool ergänzen (Kurve Working Load über dem Druck, Druck in der Trennfuge nach Schritt 1 und 2). -->

</div>
