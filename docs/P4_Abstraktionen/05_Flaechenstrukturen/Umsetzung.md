---
icon: material/alpha-a-box
hide:
  - toc
---

# Umsetzung von SHELL-Elementen in ANSYS

Wie bei den Balken führen zwei Wege zum Flächenkörper, man nimmt **einen** davon. Bei Weg 1 trägt man die Dicke in Mechanical ein, bei Weg 2 bestimmt SpaceClaim sie selbst.

<figure style="text-align:left;">
    <img src="../images/Zwei_Wege_Flaeche.excalidraw.png" alt="Weg 1: Fläche zeichnen, Weg 2: vorhandenen Volumenkörper mit Midsurface umwandeln, beide ergeben einen Flächenkörper mit Dicke" width="700" class="no-lightbox">
</figure>

## Weg 1: neu zeichnen (Fläche, SpaceClaim)

<!-- --8<-- [start:Flaechen_erstellen] -->
In SpaceClaim Flächen in einer beliebigen Ebene erstellen

!!! warning "Im Workbench Projektmenü Analyse Typ **NICHT** umstellen!"

<!-- --8<-- [end:Flaechen_erstellen] -->

## Weg 2: vorhandenen Volumenkörper umwandeln (Midsurface, SpaceClaim)

<!-- --8<-- [start:Flaechen_ableiten] -->

Diese Option ist besonders praktisch wenn man bereits viele Flächenstrukturen hat und diese schnell mit SHELL Elementen modellieren möchte.
<figure style="text-align:left;">
    <img src="../images/SpaceClaim.png" alt="SHELL in SpaceClaim erstellen mit Extract" width="1000">
</figure>

<div class="steps" markdown="1" data-kategorie="Geometrie">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Volumenkörper muss vorhanden sein</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2"><code>Reiter Prepare → Midsurface</code> klicken</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2"><code>Detailfenster → Use Range</code> auswählen und Dickenbereich des Bauteils angeben</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2"><code>Strukturbaum → Volumenkörper</code> auswählen (ggf. mehrere) und im <code>Grafikfenster</code> mit <code>OK</code> bestätigen</p>
  </div>

</div>
<!-- --8<-- [end:Flaechen_ableiten] -->

!!! info "Ab hier ist das weitere Vorgehen für beide Wege gleich"

## Dicke einstellen

<!-- --8<-- [start:Dicke_einstellen] -->
In Mechanical im <code>Strukturbaum</code> die jeweilige <code>Fläche (Surface)</code> auswählen und unter <code>Detailfenster → Thickness</code> die Dicke einstellen.

<figure style="text-align:left;">
    <img src="../images/Dicke.png" alt="Einstellung Mechanical Dicke" width="400">
</figure>
<!-- --8<-- [end:Dicke_einstellen] -->

## Elementdarstellung (nur optisch, also optional)

<!-- --8<-- [start:Elementdarstellung] -->
Analog zum BEAM Element können wir hier auch die Darstellung einstellen:

In Mechanical `Strukturbaum → Mesh` auswählen und in der Menüleiste oben `Reiter Display → Thick Shells and Beams` auswählen.

<figure style="text-align:left;">
    <img src="../images/ThickShells.png" alt="Thick Shells and Beams" width="700">
</figure>

Im Netz werden die SHELL-Elemente dann mit Dicke dargestellt (statt nur als Fläche).
<!-- --8<-- [end:Elementdarstellung] -->

## Randbedingungen

<!-- --8<-- [start:Randbedingungen] -->
Analog zu den `BEAM` Elementen gilt auch hier:

Durch den zusätzlichen Rotationsfreiheitsgrad setzt ein `Fixed Support` jetzt sowohl die Verschiebungen als auch die Rotationen auf Null.  

Außerdem muss ggf. mit dem Lagerungstyp `Fixed Rotation` darauf geachtet werden, dass Bauteile nicht unerwünscht um ihre Längsachse rotieren (Starrkörperbewegung verhindern).

<figure style="text-align:left;">
    <img src="../../04_Linienstrukturen/images/FixedRotation.png" alt="Fixed Rotation" width="500">
</figure>

Im `Detailfenster` können dort die entsprechenden Rotationsachsen wieder freigegeben werden wenn gewünscht.
<!-- --8<-- [end:Randbedingungen] -->
