---
icon: material/image-outline
hide:
  - toc
sektion: Ergebnisse prüfen und darstellen
title: Bilder speichern
order: 230
kurz: Ergebnisbilder in hoher Auflösung und was darauf gehört
thumb: images/Legende_obere_Grenze.png
---

# :material-image-outline: Bilder speichern

Ein Bildschirmfoto reicht für eine Notiz. Für einen Bericht oder eine Abschlussarbeit speichert Mechanical das Bild in höherer Auflösung und mit weißem Hintergrund.

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Ergebnisbild in hoher Auflösung speichern">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Grafikfenster groß ziehen</p>
    <p>Die Zahl der Bildpunkte hängt an der Größe des Grafikfensters.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Bildexport öffnen</p>
    <p><code>Reiter Home → Images → Image to File</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Haken bei Current Graphics Display entfernen</p>
    <p>Solange der Haken sitzt, speichert Mechanical nur eine Kopie des Bildschirms. Erst ohne Haken erscheinen die Einstellungen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Auflösung und Hintergrund wählen</p>
    <p><code>Graphics Resolution: High resolution (4:1)</code> und <code>Background: White</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schrift größer machen</p>
    <p><code>Font Magnification Factor</code> erhöhen. In einem Bericht oder einer Abschlussarbeit wird das Bild meist verkleinert, mit der normalen Schrift sind Legende und Werte dann nicht mehr lesbar.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Speichern</p>
    <p>Als Dateityp PNG wählen und einen Namen vergeben, der sagt, was das Bild zeigt.</p>
  </div>

</div>

<!-- ENTWURF: Bildschirmfoto des Fensters Image to File Preferences aus 2025 R2 ergänzen. -->

- Mechanical merkt sich die Einstellungen für das nächste Bild.
- `Image` im Strukturbaum ist ein festes Bildschirmfoto, so wie in [Praktikum 3](../../P3_Vernetzung/02_ANSYS_Umsetzung/Ergebnis_Tracking.md) benutzt. `Figure` merkt sich nur Ansicht und Skala und zeigt immer das aktuelle Ergebnis.

## Was auf ein Ergebnisbild gehört

- [ ] Farblegende mit Einheit
- [ ] Schrift so groß, dass sie im verkleinerten Bild noch lesbar ist
- [ ] Größter Wert als Zahl, mit Etikett an der Stelle
- [ ] Bei Verformungen: Ausgangsgeometrie und der Faktor der Überhöhung in der Legende (`Rechtsklick Legende → Deformation Scale Factor`)
- [ ] Eine Ansicht, in der man die Stelle erkennt: erst die Übersicht, dann das Detail
- [ ] Bei Vergleichen: gleiche Ansicht und gleiche Farbskala

Zu einem Bericht gehören außerdem je ein Bild der Lasten und Lager und ein Bild des Netzes an der Stelle, die zählt.
