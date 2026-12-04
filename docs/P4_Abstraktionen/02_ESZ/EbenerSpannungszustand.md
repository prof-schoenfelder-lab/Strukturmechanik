---
icon: material/texture-box
hide:
  - toc
---

# Ebener Spannungszustand

Unser nächstes Thema ist die erste „richtige“ Abstraktionsmöglichkeit: die `2D-Abstraktion`.  
Dabei wird das 3D-Modell um eine Dimension reduziert und nur noch als Ebene/Fläche betrachtet.

<figure style="text-align:left;">
    <img src="../images/2D_ebener_Spannungszustand.excalidraw.png" alt="ebener Spannungszustand" width="800" class="no-lightbox">
</figure>

## Was passiert in z?

Beide 2D-Modelle liegen in der x-y-Ebene. Sie unterscheiden sich nur in der Annahme für die weggelassene Richtung z:

<figure style="text-align:left;">
    <img src="../images/2D_ESZ_EVZ.excalidraw.png" alt="Plane Stress: Balken von der Seite mit freien Seitenflächen, Plane Strain: langer Damm im Querschnitt" width="900" class="no-lightbox">
</figure>

!!! info "Merksatz"

    **Ebener Spannungszustand (`Plane Stress`):** Wenn die Seitenflächen in z frei sind und die Last in der x-y-Ebene liegt, ist die Spannung in z null (\(\sigma_z = 0\)). Das gilt für dünne Bauteile und auch für unseren Balken von der Seite.

    **Ebener Verzerrungszustand (`Plane Strain`):** Wenn das Bauteil in z sehr lang ist und Querschnitt und Last entlang z gleich bleiben, ist die Dehnung in z null (\(\varepsilon_z = 0\)). ANSYS rechnet Kräfte dann je Millimeter Tiefe.
