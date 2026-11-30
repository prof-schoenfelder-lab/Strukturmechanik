---
hide:
 - toc
---

# Kugel-Ring Versuch

Das Beispiel für die Rotationssymmetrie ist ein klassischer Werkstoffversuch für spröde Materialien, der Kugel-Ring Versuch. Dabei liegt eine Scheibe auf einem Auflagerring auf und wird in der Mitte mit einer Kugel belastet (hier als Einzelkraft abstrahiert):

<figure style="text-align:center;">
  <img src="../images/KugelRing.excalidraw.png" alt="Kugel-Ring Versuch" width="400" class="no-lightbox">
</figure>

## Gegeben

### Material

Glas

- Elastizitätsmodul: \(E = 70\,\mathrm{GPa}\)
- Querkontraktionszahl: \(\nu = 0{,}23\)

### Geometrie

Kreisförmige Scheibe

- Auflagerradius \(r = 30\,\mathrm{mm}\)
- Probenradius \(R = 40\,\mathrm{mm}\)
- Probendicke \(h = 5\,\mathrm{mm}\)

### Vernetzung

- Netzgröße global: \(0,5\,\mathrm{mm}\) (in 2D können wir feiner vernetzen)

### Randbedingungen

**Lagerung:**

- entsprechend Skizze

**Belastung:**

- Die Kraft $F=1000\,\mathrm{N}$ wird aus numerischen Gründen auf eine Fläche mit dem Radius von 1mm verteilt.

## Aufgabenstellung

!!! abstract "Die Aufgabe mit der 2D Abstraktion / Rotationssymmetrie lösen"

## Hinweise


??? tip "<code>HINWEIS</code>: Geometrie (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/03_Rotationssymmetrie/Umsetzung.md:Geometrie"

??? tip "<code>HINWEIS</code>: Workbench Projektmenü Einstellungen (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/03_Rotationssymmetrie/Umsetzung.md:WBProjektmenue"

??? tip "<code>HINWEIS</code>: Mechanical-Einstellungen (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/03_Rotationssymmetrie/Umsetzung.md:Mechanical"

??? tip "<code>HINWEIS</code>: Randbedingungen (klicken zum aufklappen)"

    --8<-- "P4_Abstraktionen/03_Rotationssymmetrie/Umsetzung.md:Randbedingungen"

??? tip "<code>HINWEIS</code>: Last und Lager setzen (klicken zum aufklappen)"

    - Last und Lager brauchen Punkte auf den Kanten: die Kontur gleich mit Punkten bei x = 1 mm (oben, Ende der Lastfläche) und x = 30 mm (unten, Auflagerring) zeichnen.
    - Die Kraft für den ganzen Umfang eintragen (1000 N), nicht anteilig.
    - Loslager am Ring: nur die y-Richtung sperren (`Displacement`, y = 0), x bleibt frei.

??? tip "<code>HINWEIS</code>: 1. Hauptspannung (klicken zum aufklappen)"

    Die erste Hauptspannung befindet sich unter `Stress` > `Maximum Principal Stress`

    Die erste Hauptspannung wird als Versagenskriterium für spröde Werkstoffe verwendet. 


## Gesucht

Die folgenden Größen berechnen:

### Die maximale Durchbiegung im Bauteil \(u_\text{max}\) in mm

<div class="numeric-question" data-answer="0.064" data-tolerance="0.005" data-points="5" data-attempts="5"  data-hints="Loslager am Ring eingestellt? Material zugeordnet? Rotationssymmetrie eingestellt? Netzgröße 0,5 mm eingestellt?" data-diagnose="0.0212: Dieser Wert entsteht mit dem Standardmaterial Structural Steel (E = 200 GPa) statt Glas (E = 70 GPa). Ist das vorgegebene Material angelegt und dem Körper zugeordnet? | 0.0428: Dieser Wert entsteht, wenn der Auflagerring als Festlager hält. Laut Skizze hält er nur in y (Loslager), radial darf sich die Scheibe bewegen. | 0.1185: Dieser Wert entsteht, wenn das Lager am Außenrand (r = 40 mm) sitzt statt am Auflagerring (r = 30 mm). | 0.0080: Dieser Wert entsteht, wenn die Kraft auf der ganzen Oberseite verteilt ist statt auf r ≤ 1 mm, oder wenn die ganze Unterseite gehalten ist statt nur der Auflagerring.">
</div>

### Die maximale 1. Hauptspannung im Bauteil \(\sigma_\text{1}\) in MPa

<div class="numeric-question" data-answer="82.5" data-tolerance="1.0" data-points="5" data-attempts="5"  data-hints="Loslager am Ring eingestellt? Material zugeordnet? Rotationssymmetrie eingestellt? Netzgröße 0,5 mm eingestellt?" data-diagnose="68.19: Dieser Wert entsteht, wenn der Auflagerring als Festlager hält. Laut Skizze hält er nur in y (Loslager). | 201.2: Das ist die von-Mises-Vergleichsspannung unter der Last. Gefragt ist die 1. Hauptspannung (Maximum Principal Stress). | 92.47: Dieser Wert entsteht, wenn das Lager am Außenrand (r = 40 mm) sitzt statt am Auflagerring (r = 30 mm). | 5.49: Dieser Wert entsteht, wenn die Kraft auf der ganzen Oberseite verteilt ist statt auf r ≤ 1 mm. | 50.4: Dieser Wert entsteht, wenn die ganze Unterseite gehalten ist statt nur der Auflagerring. | 86.59: Dieser Wert entsteht mit dem Standardmaterial Structural Steel (andere Querkontraktionszahl als Glas) oder mit einem zu groben Netz. Material und Netzgröße 0,5 mm prüfen.">
</div>

<!-- Lösungsbilder - werden automatisch angezeigt, wenn alle Fragen beantwortet sind -->
<div class="solution-images">

🎯 <strong>Lösung</strong>

<figure style="text-align:center;">
  <img src="../images/Uebung03_umax.png" alt="maximale Durchbiegung" width="900">
  <figcaption>Maximale Durchbiegung</figcaption>
</figure>

<figure style="text-align:center;">
  <img src="../images/Uebung03_sigmamax.png" alt="maximale 1. Hauptspannung" width="900">
  <figcaption>Maximale 1. Hauptspannung</figcaption>
</figure>

</div>
