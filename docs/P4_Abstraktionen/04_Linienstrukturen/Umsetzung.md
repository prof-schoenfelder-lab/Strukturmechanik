---
icon: material/alpha-a-box
hide:
  - toc
---

# Umsetzung von BEAM-Elementen in ANSYS

Zum Linienkörper führen zwei Wege. Man nimmt **einen** davon, je nachdem, ob schon ein Volumenkörper da ist. Bei Weg 2 ordnet SpaceClaim das Profil selbst zu.

<figure style="text-align:left;">
    <img src="../images/Zwei_Wege_Linie.excalidraw.png" alt="Weg 1: Linie zeichnen und Profil zuweisen, Weg 2: vorhandenen Volumenkörper mit Extract umwandeln, beide ergeben einen Linienkörper mit Profil" width="700" class="no-lightbox">
</figure>

## Weg 1: neu zeichnen (Linie und Profil, SpaceClaim)

<!-- --8<-- [start:Linienstruktur_erstellen] -->
<figure style="text-align:left;">
    <img src="../images/SpaceClaim1.png" alt="Balken in SpaceClaim erstellen" width="800">
</figure>

<div class="steps" markdown="1" data-kategorie="Geometrie">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Linie zeichnen</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Linie auswählen und unter <code>Reiter Prepare → Profiles</code> das gewünschte Profil zuweisen</p>
  </div>

</div>
<!-- --8<-- [end:Linienstruktur_erstellen] -->

## Weg 2: vorhandenen Volumenkörper umwandeln (Extract, SpaceClaim)

<!-- --8<-- [start:Linienstruktur_umwandeln] -->

Diese Option ist besonders praktisch wenn man bereits viele Linienstrukturen hat und diese schnell mit BEAM Elementen modellieren möchte.

<figure style="text-align:left;">
    <img src="../images/SpaceClaim2.png" alt="Balken in SpaceClaim erstellen mit Extract" width="800">
</figure>

<div class="steps" markdown="1" data-kategorie="Geometrie">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Volumenkörper muss vorhanden sein</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2"><code>Reiter Prepare → Extract</code> klicken und den Volumenkörper auswählen</p>
  </div>

</div>
<!-- --8<-- [end:Linienstruktur_umwandeln] -->

!!! info "Ab hier ist das weitere Vorgehen für beide Wege gleich"

## Profilgeometrie anpassen

<!-- --8<-- [start:ProfilAnpassen] -->
In Mechanical unter <code>Strukturbaum → Cross Sections</code> das jeweilige `Profil` auswählen und unter <code>Detailfenster → Dimensions</code> die Größe anpassen.

<figure style="text-align:left;">
    <img src="../images/Mechanical1.png" alt="Einstellung Mechanical 1" width="300">
</figure>
<!-- --8<-- [end:ProfilAnpassen] -->

## Elementdarstellung (nur optisch, also optional)

<!-- --8<-- [start:Elementdarstellung] -->
In Mechanical `Strukturbaum → Mesh` auswählen und in der Menüleiste oben `Reiter Display → Thick Shells and Beams` auswählen.

<figure style="text-align:left;">
    <img src="../images/Mechanical2.png" alt="Thick Shells and Beams" width="700">
</figure>

Im Netz werden die BEAM-Elemente dann mit ihrem Querschnitt dargestellt (statt nur als Linie).
<!-- --8<-- [end:Elementdarstellung] -->

## Ergebnisdarstellung (für die gefragte Spannung einschalten)

<!-- --8<-- [start:Ergebnisdarstellung] -->
In Mechanical `Strukturbaum → Solution` auswählen und `Detailfenster → Beam Section Results: Yes` einstellen.

<figure style="text-align:left;">
    <img src="../images/Mechanical3.png" alt="Beam Section Results" width="400">
</figure>

Die Ergebnisse werden dann auf den Querschnitt gemappt (für Standardprofile), wodurch die Ergebnisdarstellung den bisherigen 3D-Analysen ähnlicher wird. Die Lösung der Übung ist mit dieser Einstellung gerechnet.
<!-- --8<-- [end:Ergebnisdarstellung] -->

## Randbedingungen

<!-- --8<-- [start:Randbedingungen] -->
Durch den zusätzlichen Rotationsfreiheitsgrad setzt ein `Fixed Support` jetzt sowohl die Verschiebungen als auch die Rotationen auf Null.  

Außerdem muss ggf. mit dem Lagerungstyp `Fixed Rotation` darauf geachtet werden, dass Bauteile nicht unerwünscht um ihre Längsachse rotieren (Starrkörperbewegung verhindern).

<figure style="text-align:left;">
    <img src="../images/FixedRotation.png" alt="Fixed Rotation" width="500">
</figure>

Im `Detailfenster` können dort die entsprechenden Rotationsachsen wieder freigegeben werden wenn gewünscht.
<!-- --8<-- [end:Randbedingungen] -->
