---
hide:
 - toc
---

# Zweiseitig gelagerter Balken mit Flächenlast

Wieder unser bekanntes Beispiel, diesmal in 1D-Abstraktion mit `BEAM`-Elementen:

<figure style="text-align:center;">
  <img src="../../02_ESZ/images/Uebung01-2D.excalidraw.png" alt="Uebung 1 2D" width="400" class="no-lightbox">
</figure>

## Gegeben

### Material

Stahl

- Elastizitätsmodul: \(E = 210\,\mathrm{GPa}\)
- Querkontraktionszahl: \(\nu = 0{,}3\)

### Geometrie

Balken mit rechteckigem Querschnitt

- Länge \(L = 1000\,\mathrm{mm}\)
- Breite \(b = 30\,\mathrm{mm}\)
- Höhe \(h = 30\,\mathrm{mm}\)

### Vernetzung

- Netzgröße global: \(10\,\mathrm{mm}\)

### Randbedingungen

**Lagerung:**

- entsprechend Skizze  
- Darauf achten, dass der Balken sich nicht um seine Längsachse dreht

**Belastung:**

- Gleichmäßig verteilte Belastung mit einer resultierenden Kraft  
  \(F = 1000\,\mathrm{N}\) über die gesamte Balkenlänge.

## Aufgabenstellung

!!! abstract "Die Aufgabe mit der 1D-Abstraktion mit BEAM-Elementen lösen."

!!! abstract "Zusatz: Alle möglichen Symmetrien verwenden."

## Hinweise

??? tip "<code>HINWEIS</code>: Geometrie, einer von zwei Wegen (klicken zum Aufklappen)"

    <figure style="text-align:left;">
    <img src="../images/Zwei_Wege_Linie.excalidraw.png" alt="Weg 1: Linie zeichnen und Profil zuweisen, Weg 2: vorhandenen Volumenkörper mit Extract umwandeln, beide ergeben einen Linienkörper mit Profil" width="700" class="no-lightbox">
    </figure>

    **Weg 1: neu zeichnen**

    --8<-- "P4_Abstraktionen/04_Linienstrukturen/Umsetzung.md:Linienstruktur_erstellen"

    **Weg 2: einen vorhandenen Volumenkörper umwandeln**

    --8<-- "P4_Abstraktionen/04_Linienstrukturen/Umsetzung.md:Linienstruktur_umwandeln"

??? tip "<code>HINWEIS</code>: Profil anpassen (klicken zum Aufklappen)"

    --8<-- "P4_Abstraktionen/04_Linienstrukturen/Umsetzung.md:ProfilAnpassen"

??? tip "<code>HINWEIS</code>: Elementdarstellung (klicken zum Aufklappen)"

    --8<-- "P4_Abstraktionen/04_Linienstrukturen/Umsetzung.md:Elementdarstellung"

??? tip "<code>HINWEIS</code>: Ergebnisdarstellung für die Spannung (klicken zum Aufklappen)"

    --8<-- "P4_Abstraktionen/04_Linienstrukturen/Umsetzung.md:Ergebnisdarstellung"

??? tip "<code>HINWEIS</code>: Randbedingungen (klicken zum Aufklappen)"

    --8<-- "P4_Abstraktionen/04_Linienstrukturen/Umsetzung.md:Randbedingungen"

## Gesucht

Die folgenden Größen berechnen:

### Die maximale Durchbiegung im Bauteil \(u_\text{max}\) in mm

<div class="numeric-question" data-answer="0.92055" data-tolerance="0.03" data-points="5" data-attempts="5"  data-hints="Anstieg (Rotation) am Lager fälschlich durch Fixed Support auf Null gesetzt? Netzgröße 10 mm eingestellt?" data-diagnose="0.1858: Dieser Wert entsteht, wenn die Drehung an den Lagern gesperrt ist (Fixed Support). Die Lager müssen die Drehung zulassen. | 0.967: Dieser Wert entsteht mit dem Standardmaterial Structural Steel (E = 200 GPa) statt des vorgegebenen Stahls (E = 210 GPa). Ist das vorgegebene Material angelegt und dem Körper zugeordnet? | 0.384: Dieser Wert entsteht, wenn ein Balkenende eingespannt ist (Fixed Support) und das andere gelenkig. Beide Lager müssen die Drehung zulassen.">
</div>

### Die maximale von-Mises-Vergleichsspannung im Bauteil \(\sigma_\text{von Mises}\) in MPa

<div class="numeric-question" data-answer="27.778" data-tolerance="0.25" data-points="5" data-attempts="5"  data-hints="Anstieg (Rotation) am Lager fälschlich durch Fixed Support auf Null gesetzt? Netzgröße 10 mm eingestellt? Beam Section Results auf Yes?" data-diagnose="18.52: Dieser Wert entsteht, wenn die Drehung an den Lagern gesperrt ist (Fixed Support). Die Lager müssen die Drehung zulassen.">
</div>

<!-- Lösungsbilder - werden automatisch angezeigt, wenn alle Fragen beantwortet sind -->
<div class="solution-images">

🎯 <strong>Lösung</strong>

<figure style="text-align:center;">
  <img src="../images/Uebung01_BEAM_umax.png" alt="maximale Durchbiegung" width="900">
  <figcaption>Maximale Durchbiegung</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Uebung01_BEAM_sigmamax.png" alt="maximale Vergleichsspannung" width="900">
  <figcaption>Maximale Vergleichsspannung</figcaption>
</figure>

</div>
