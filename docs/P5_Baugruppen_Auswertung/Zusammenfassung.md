---
title: Zusammenfassung
icon: material/head-snowflake
hide:
  - toc
---

# :material-head-snowflake: Zusammenfassung

In diesem Praktikum kamen mehrere Bauteile zusammen. Am Flanschrohr haben Sie ausprobiert, was Kontakte, Schrauben und Werkstoff mit dem Ergebnis machen, und das Ergebnis geprüft, dargestellt und bewertet.

!!! bug "ENTWURF: Kernaussagen sind ein Vorschlag"
    Die Kästen fassen die Seiten zusammen. Die Kernaussagen für den Spickzettel formuliert Felix.

## Das Wichtigste für die Prüfung

<div class="steps" markdown="1" data-spickzettel="ja">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Körper fest verbinden: Share Topology</p>
    <p>Wenn Körper fest miteinander verbunden sein sollen, dann <code>Share Topology</code> einstellen: Die Körper teilen sich die Knoten.</p>
    <p>Wenn <code>Share Topology</code> nicht eingestellt ist, dann legt Mechanical automatisch Kontakte mit <code>Bonded</code> (Verbund) an. Die Fugen sind verklebt und halten auch auf Zug.</p>
    <p><strong>Einstellen:</strong> in SpaceClaim oberste Komponente, <code>Properties → Share Topology: Share</code>. <strong>Ansehen:</strong> <code>Strukturbaum → Connections → Contacts</code>, die Kontaktart steht unter <code>Detailfenster → Type</code>.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Fuge kann aufgehen: Kontaktart wählen</p>
    <p>Wenn sich Körper voneinander trennen können oder sich erst unter Last berühren, dann mit Kontakt rechnen und die Kontaktart danach wählen, ob die Fuge abheben und ob sie gleiten darf.</p>
    <p><img src="../01_Verbindungen/images/Kontaktarten.excalidraw.png" alt="Die fünf Kontaktarten: Verbund (Bonded) hebt nicht ab und gleitet nicht, linear. Kein Abheben (No Separation) gleitet nur, linear. Reibungsfrei (Frictionless) hebt ab und gleitet, rau (Rough) hebt nur ab, Reibung (Frictional) hebt ab und gleitet mit Reibungszahl, alle drei nichtlinear." width="900"></p>
    <p><code>Bonded</code> (Verbund) und <code>No Separation</code> (kein Abheben) rechnen linear. <code>Frictionless</code> (reibungsfrei), <code>Rough</code> (rau) und <code>Frictional</code> (Reibung) lassen das Abheben zu, die Rechnung wird nichtlinear.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Schrauben: Balken, Vorspannung, Kraft</p>
    <p>Schrauben können als Balken (<code>Beam</code>) zwischen Kopf- und Mutterauflage abstrahiert werden.</p>
    <p>Die Schraubenvorspannung muss beachtet werden: <code>Bolt Pretension</code> (Schraubenvorspannung) in Schritt 1 mit <code>Load</code>, in Schritt 2 mit <code>Lock</code>, die Betriebslast erst in Schritt 2.</p>
    <p>Ausgewertet wird am Ende nur die Schraubenkraft: Probe <code>Bolt Pretension</code>, <code>Working Load</code>. Daraus folgen die Spannung im Schaft und die Sicherheit gegen die Dehngrenze.</p>
  </div>

</div>

## Weitere Kernaussagen

<div class="steps" markdown="1" data-spickzettel="ja">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Ergebnisse prüfen</p>
    <p>Nach jeder Rechnung dieselbe Reihenfolge: Verformung, Kräfte, Spannung, Netz, Bewertung.</p>
    <p><strong>1. Verformung:</strong> <code>Reiter Result → Edges → Show Undeformed Wireframe</code>, Maßstab <code>1.0 (True Scale)</code> und überhöht vergleichen, den Faktor über <code>Rechtsklick Legende → Deformation Scale Factor</code> einblenden.</p>
    <p><strong>2. Kräfte:</strong> <code>Rechtsklick Strukturbaum Solution → Insert → Probe → Force Reaction</code>, die Summe muss zu den Lasten passen.</p>
    <p><strong>3. Bewertung:</strong> Wenn die Vergleichsspannung über der Streckgrenze liegt, dann gilt die lineare Rechnung dort nicht mehr. Singularitäten werden nicht bewertet.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Spannungen darstellen</p>
    <p>Wenn eine Spitze die Farbskala beherrscht, dann die obere Grenze setzen, damit der Rest des Bauteils sichtbar wird.</p>
    <p><strong>1. Grenze:</strong> in der Legende den zweiten Wert von oben doppelklicken und eintippen.</p>
    <p><strong>2. Lokale Maxima:</strong> <code>Rechtsklick Grafikfenster → Create Local Max Probes</code>, jede Spitze erklären.</p>
    <p><strong>3. Vergleich:</strong> gleiche Skala über <code>Rechtsklick Legende → Named Legends</code>.</p>
    <p><strong>4. Bild:</strong> <code>Reiter Home → Images → Image to File</code>, ohne <code>Current Graphics Display</code>, mit <code>4:1</code>, weißem Hintergrund und größerer Schrift (<code>Font Magnification Factor</code>).</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Duktil oder spröde</p>
    <p>Wenn der Werkstoff duktil ist (Stahl), dann zählt die Vergleichsspannung nach von Mises gegen die Streckgrenze.</p>
    <p>Wenn der Werkstoff spröde ist (Grauguss), dann zählt die 1. Hauptspannung (<code>Maximum Principal</code>), also die Zugspannung, gegen die Zugfestigkeit.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Knicken und Beulen</p>
    <p>Wenn ein schlankes Bauteil unter Druck steht, dann zusätzlich zur statischen Rechnung <code>Eigenvalue Buckling</code> rechnen. Lastfaktor mal aufgebrachte Last ergibt die Knicklast.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Lastart</p>
    <p>Wenn sich die Last langsam ändert, dann statisch rechnen. Wenn sie sich schnell ändert, dann zuerst die Eigenfrequenzen rechnen. Wenn sie sich oft wiederholt, dann zählt die Ermüdung: Ausschlag, Mittelspannung, Kerben.</p>
  </div>

</div>

## Zum Schluss: Knotenpunkt

Zum Ausprobieren und Spielen: In [Knotenpunkt](https://fing-spool.htwk-leipzig.de/knotenpunkt/) bauen Sie ein Tragwerk aus Stäben, die FEM rechnet es sofort. Gerechnet wird als Fachwerk mit Gelenken oder als Rahmen mit steifen Knoten, derselbe Unterschied wie Drehgelenk und Verbund am Kurbelarm.

<figure style="text-align:center;">
  <a href="https://fing-spool.htwk-leipzig.de/knotenpunkt/"><img src="../04_Ausblick/images/Knotenpunkt.png" alt="Knotenpunkt: ein Tor aus zwei Stützen und einem Riegel, seitliche Kraft 4,5 kN, rechts Werte wie Masse und Profile, Schalter Fachwerk oder Rahmen, Knopf Abgeben und rechnen" width="800"></a>
  <figcaption>Knotenpunkt: Das Tor ist als Fachwerk noch verschieblich, es fehlt eine Diagonale</figcaption>
</figure>

- Gewertet wird die Masse, wenn das Tragwerk hält: Je leichter, desto besser.
- Wenn Ihr Tragwerk hält, dann erzeugt der Knopf „Kommilitonen herausfordern“ einen Link. Wer ihn öffnet, baut dasselbe Bauteil nach denselben Regeln und sieht am Ende, wer gewonnen hat.
- Erreichbar im HTWK-Netz oder über VPN.
