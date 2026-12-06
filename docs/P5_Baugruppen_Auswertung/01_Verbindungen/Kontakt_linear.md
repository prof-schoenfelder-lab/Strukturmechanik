---
icon: material/link-variant
hide:
  - toc
sektion: Kontakte
title: Linearer Kontakt
order: 70
kurz: "Share Topology aus: Mechanical legt Kontakte von selbst an, alle Bonded"
thumb: images/Kachel_Linear.excalidraw.png
typ: uebung
---

# :material-link-variant: Linearer Kontakt

Dasselbe [Flanschrohr](Flanschrohr_Share_Topology.md), jetzt mit getrennten Körpern und Kontakt.

## Welche Kontakte rechnen linear?

Dieselben fünf Kontaktarten wie bei [Bauteile verbinden](Verbindungen.md#kontaktarten), jetzt sortiert nach der Frage: Kann die Fuge abheben?

<!-- kontaktarten-linear:start -->
<figure style="text-align:center;">
<svg viewBox="0 0 960 270" width="960" style="max-width:100%;height:auto" role="img" aria-label="Die fünf Kontaktarten als Animation: An jedem Klotz wird erst nach oben gezogen, dann zur Seite geschoben. Bonded: nichts bewegt sich. No Separation: gleitet nur, Reibungszahl 0. Frictionless: hebt ab und gleitet, Reibungszahl 0. Rough: hebt nur ab, Reibungszahl unendlich. Frictional: hebt ab und gleitet erst, wenn die Reibung überwunden ist, Reibungszahl im Praktikum 0,12. Bonded und No Separation rechnen linear, die anderen drei nichtlinear.">
  <defs><marker id="p5kar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
  <g font-family="Source Sans Pro, sans-serif" font-size="15" fill="#2E3639" text-anchor="middle">
    <rect x="4" y="4" width="376" height="262" rx="8" fill="#F2F6F9" stroke="#E2E8EC"/>
    <rect x="388" y="4" width="568" height="262" rx="8" fill="#FDF2F8" stroke="#F5CCE3"/>
    <text x="192" y="32" font-weight="700" font-size="18" fill="#022541">linear: Die Fuge bleibt immer zu</text>
    <text x="672" y="32" font-weight="700" font-size="18" fill="#E5007D">nichtlinear: Die Fuge kann abheben</text>
    <g transform="translate(0 44)">
    <text x="96" y="28" font-weight="700" font-size="17" fill="#022541">Bonded</text>
    <text x="96" y="48" font-size="14" fill="#6b757a">Verbund</text>
    <rect x="21" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0;0 0"/>
      <rect x="60" y="110" width="72" height="40" fill="#E3F3FB" stroke="#2E3639"/>
      <line x1="96" y1="104" x2="96" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="136" y1="128" x2="168" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="96" y="204" fill="#2E3639">abheben: nein</text>
    <text x="288" y="28" font-weight="700" font-size="17" fill="#022541">No Separation</text>
    <text x="288" y="48" font-size="14" fill="#6b757a">kein Abheben</text>
    <rect x="213" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 0;0 0;0 0;0 0;0 0;30 0;30 0;0 0;0 0"/>
      <rect x="252" y="110" width="72" height="40" fill="#E3F3FB" stroke="#2E3639"/>
      <line x1="288" y1="104" x2="288" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="328" y1="128" x2="360" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="288" y="204" fill="#2E3639">abheben: nein</text>
    <text x="480" y="28" font-weight="700" font-size="17" fill="#022541">Frictionless</text>
    <text x="480" y="48" font-size="14" fill="#6b757a">reibungsfrei</text>
    <rect x="405" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 -20;0 -20;0 0;0 0;0 0;30 0;30 0;0 0;0 0"/>
      <rect x="444" y="110" width="72" height="40" fill="#E3F3FB" stroke="#2E3639"/>
      <line x1="480" y1="104" x2="480" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="520" y1="128" x2="552" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="480" y="204" fill="#009EE3">abheben: ja</text>
    <text x="672" y="28" font-weight="700" font-size="17" fill="#022541">Rough</text>
    <text x="672" y="48" font-size="14" fill="#6b757a">rau</text>
    <rect x="597" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <polygon points="636,151 636,150 642,146 648,150 654,146 660,150 666,146 672,150 678,146 684,150 690,146 696,150 702,146 708,150 708,151" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.55;0.72;0.88;0.97;1" values="0 0;0 0;0 -20;0 -20;0 0;0 0;0 0;0 0;0 0;0 0;0 0"/>
      <rect x="636" y="110" width="72" height="36" fill="#E3F3FB" stroke="#2E3639"/>
      <polygon points="636,145 636,150 642,146 648,150 654,146 660,150 666,146 672,150 678,146 684,150 690,146 696,150 702,146 708,150 708,145" fill="#E3F3FB" stroke="none"/>
      <polyline points="636,150 642,146 648,150 654,146 660,150 666,146 672,150 678,146 684,150 690,146 696,150 702,146 708,150" fill="none" stroke="#2E3639"/>
      <line x1="672" y1="104" x2="672" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="712" y1="128" x2="744" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="672" y="204" fill="#009EE3">abheben: ja</text>
    <text x="864" y="28" font-weight="700" font-size="17" fill="#022541">Frictional</text>
    <text x="864" y="48" font-size="14" fill="#6b757a">Reibung</text>
    <rect x="789" y="150" width="150" height="26" fill="#DDE1E3" stroke="#2E3639"/>
    <polygon points="828,151 828,150 834,148 840,150 846,148 852,150 858,148 864,150 870,148 876,150 882,148 888,150 894,148 900,150 900,151" fill="#DDE1E3" stroke="#2E3639"/>
    <g><animateTransform attributeName="transform" type="translate" dur="8s" repeatCount="indefinite" keyTimes="0;0.1;0.25;0.38;0.48;0.55;0.66;0.76;0.88;0.97;1" values="0 0;0 0;0 -20;0 -20;0 0;0 0;0 0;30 0;30 0;0 0;0 0"/>
      <rect x="828" y="110" width="72" height="38" fill="#E3F3FB" stroke="#2E3639"/>
      <polygon points="828,147 828,150 834,148 840,150 846,148 852,150 858,148 864,150 870,148 876,150 882,148 888,150 894,148 900,150 900,147" fill="#E3F3FB" stroke="none"/>
      <polyline points="828,150 834,148 840,150 846,148 852,150 858,148 864,150 870,148 876,150 882,148 888,150 894,148 900,150" fill="none" stroke="#2E3639"/>
      <line x1="864" y1="104" x2="864" y2="72" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.08;0.42;0.48;1" values="0;1;1;0;0"/></line>
      <line x1="904" y1="128" x2="936" y2="128" stroke="#E53009" stroke-width="2.5" marker-end="url(#p5kar)" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.55;0.9;0.97;1" values="0;0;1;1;0;0"/></line>
    </g>
    <text x="864" y="204" fill="#009EE3">abheben: ja</text>
    </g>
  </g>
</svg>
</figure>
<!-- kontaktarten-linear:ende -->

!!! tip "Erkenntnis"
    - Wenn die Fuge immer zu bleibt, also mit `Bonded` (Verbund) oder `No Separation` (kein Abheben), dann bleibt das Modell gleich steif: Die Rechnung bleibt linear.
    - Wenn eine Kontaktart das Abheben zulässt, dann kann von der Last abhängen, wo die Flächen noch aufeinanderliegen. Damit kann sich die Steifigkeit ändern: Die Rechnung ist nichtlinear.

Sie rechnen jetzt erst den linearen Fall mit `Bonded` (Verbund), dann den nichtlinearen mit `Frictional` (Reibung).

## Alles verklebt: Kontakte vom Import

<!-- rechnung-verklebt:start -->
<style>
.p5rb{max-width:600px;margin:1em auto;text-align:center}
.p5rb svg{max-width:100%;height:auto}
.p5rb-marken{display:flex;gap:.8em;justify-content:center;flex-wrap:wrap;margin-bottom:.2em}
.p5rb-marken span{padding:.25em .7em;border:1px solid #E2E8EC;border-radius:6px;background:#F2F6F9;color:#022541;font-weight:600}
.p5rb-marken b{color:#009EE3}
.p5rb-marken .aus b{color:#7A858B}
</style>
<div class="p5rb">
<div class="p5rb-marken">
<span class="aus">Share Topology: <b>aus</b></span>
<span class="">Kontakt in der Trennfuge: <b>Bonded (Verbund)</b></span>
</div>
<svg viewBox="0 0 780 340" width="600" role="img" aria-label="Flansch mit Schraube unter Zug, zwei getrennte Netze, an der Fuge verklebt, die Fuge bleibt zu">
<defs><marker id="p5stpf" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker>
<marker id="p5sthw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g transform="translate(0 170)"><g><animateTransform attributeName="transform" type="scale" dur="6s" repeatCount="indefinite" keyTimes="0;0.25;0.55;0.88;1" values="1 1;1 1;1 1.06;1 1.06;1 1"/><g transform="translate(0 -170)">
<polygon points="150,170 560,170 560,214 186,214 186,284 150,284" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<line x1="218.3" y1="170" x2="218.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="286.7" y1="170" x2="286.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="423.3" y1="170" x2="423.3" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="491.7" y1="170" x2="491.7" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="192" x2="560" y2="192" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="237" x2="186" y2="237" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="260" x2="186" y2="260" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="214" x2="186" y2="214" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="218.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="286.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="423.3" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="491.7" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#2E3639" stroke="#2E3639" stroke-width="1.5"/>
<line x1="168" y1="290" x2="168" y2="324" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="316" fill="#E53009" font-size="17">Zug</text>
<polygon points="150,170 560,170 560,126 186,126 186,56 150,56" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<line x1="201.2" y1="170" x2="201.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="252.5" y1="170" x2="252.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="303.8" y1="170" x2="303.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="355.0" y1="170" x2="355.0" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="406.2" y1="170" x2="406.2" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="457.5" y1="170" x2="457.5" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="508.8" y1="170" x2="508.8" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="148" x2="560" y2="148" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="102" x2="186" y2="102" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="79" x2="186" y2="79" stroke="#2E3639" stroke-width="0.8"/>
<line x1="150" y1="126" x2="186" y2="126" stroke="#2E3639" stroke-width="0.8"/>
<circle cx="150.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="201.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="252.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="303.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="355.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="406.2" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="457.5" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="508.8" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<circle cx="560.0" cy="170" r="4" fill="#fff" stroke="#009EE3" stroke-width="1.5"/>
<line x1="168" y1="50" x2="168" y2="16" stroke="#E53009" stroke-width="3" marker-end="url(#p5stpf)"/>
<text x="182" y="36" fill="#E53009" font-size="17">Zug</text>
<polygon points="434.0,126.0 446.0,126.0 446.0,214.0 434.0,214.0" fill="#004699"/><rect x="420" y="112" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="112" x2="431" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="112" x2="449" y2="126" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="126" x2="459" y2="126" stroke="#00964E" stroke-width="5" stroke-linecap="round"/><rect x="420" y="214" width="40" height="14" rx="2" fill="#004699"/><line x1="431" y1="214" x2="431" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="449" y1="214" x2="449" y2="228" stroke="#fff" stroke-width="1" opacity="0.6"/><line x1="421" y1="214" x2="459" y2="214" stroke="#00964E" stroke-width="5" stroke-linecap="round"/><line x1="150" y1="170" x2="560" y2="170" stroke="#00964E" stroke-width="5" stroke-linecap="round"/></g></g></g><g fill="#7A858B" font-size="16" font-style="italic"><text x="604" y="128">Getrennte Netze,</text><text x="604" y="147">an der Fuge verklebt</text><path d="M612,154 Q606,170 568,171" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/></g><g fill="#7A858B" font-size="16" font-style="italic"><text x="250" y="22">Hier zur Darstellung verschieden vernetzt.</text><text x="250" y="41">Ohne Share Topology kann das Netz auch</text><text x="250" y="60">gleich sein (symmetrische Bauteile wie hier).</text><text x="250" y="79">Die Knoten gehören trotzdem nicht zusammen.</text><path d="M366,88 Q384,120 378,164" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5sthw)"/></g>
</g>
</svg>
</div>
<!-- rechnung-verklebt:ende -->

Zuerst schalten Sie `Share Topology` aus:

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Share Topology auf None stellen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">SpaceClaim öffnen</p>
    <p><code>Rechtsklick Geometry → Edit Geometry in SpaceClaim</code></p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Share Topology auf None stellen</p>
    <p>Im Strukturbaum die oberste Komponente auswählen, im Fenster <code>Properties</code>: <code>Share Topology: None</code>. Danach SpaceClaim schließen.</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Geometrie in Mechanical neu einlesen</p>
    <p><code>Reiter Home → Update Geometry from Source</code>, dann neu vernetzen.</p>
  </div>

</div>

Sie legen dabei keinen Kontakt an, trotzdem hängt die Baugruppe zusammen:

!!! tip "Erkenntnis: Kontakte kommen von selbst"
    - Wenn sich zwei Körper an Flächen berühren, dann legt Mechanical dort beim Einlesen der Geometrie selbst einen Kontakt an. Die Kontakte stehen unter `Strukturbaum → Connections → Contacts`.
    - Die Kontaktart ist dabei immer `Bonded` (Verbund): Die Flächen sind wie verklebt.
    - Wenn Sie nichts ändern, dann rechnen Sie also mit verklebten Fugen, ohne das je eingestellt zu haben.

!!! warning "`Bonded` (Verbund) hält auch auf Zug"
    - Mit `Bonded` (Verbund) kann eine Fuge weder aufgehen noch gleiten.
    - Wenn die Fuge das in Wirklichkeit kann, dann rechnet das Modell die Baugruppe zu steif.
    - Nach dem Import also jeden Kontakt ansehen und entscheiden, ob `Bonded` (Verbund) passt.

<div class="steps" markdown="1" data-kategorie="Verbindungen" data-titel="Kontakte nach dem Import ansehen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kontakte ansehen</p>
    <p><code>Strukturbaum → Connections → Contacts</code>, jeden Kontakt einmal anklicken: Welche Flächen sind verbunden, welche Kontaktart steht unter <code>Detailfenster → Type</code>?</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kontakte umbenennen</p>
    <p><code>Rechtsklick Strukturbaum Contacts → Rename Based on Definition</code>. Die Namen zeigen dann, welche Körper der Kontakt verbindet.</p>
  </div>

</div>

### Welche Kontakte hat Mechanical angelegt, und welche Kontaktart haben sie?

<div class="multiple-choice-question" data-correct="B" data-points="5" data-attempts="2" data-hints="Unter Connections, Contacts stehen alle Kontakte. Die Kontaktart steht im Detailfenster unter Type.">
  <div class="mc-options">
    <div class="mc-option" data-value="A">
      <input type="checkbox" id="p5k0_a" name="p5k0">
      <label for="p5k0_a">Nur Flansch an Flansch, als <code>Frictional</code> (Reibung)</label>
    </div>
    <div class="mc-option" data-value="B">
      <input type="checkbox" id="p5k0_b" name="p5k0">
      <label for="p5k0_b">Flansch an Flansch, Kopf an Flansch und Mutter an Flansch, alle als <code>Bonded</code> (Verbund)</label>
    </div>
    <div class="mc-option" data-value="C">
      <input type="checkbox" id="p5k0_c" name="p5k0">
      <label for="p5k0_c">Keine, die muss man selbst anlegen</label>
    </div>
  </div>
</div>

Vor dem Rechnen stellen Sie ein, dass Mechanical die Kräfte an den Kontakten speichert:

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Kräfte an den Kontakten speichern">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Nodal Forces einschalten</p>
    <p><code>Strukturbaum → Analysis Settings</code>, dann <code>Detailfenster → Output Controls → Nodal Forces: Yes</code>. Ohne diese Einstellung meldet Mechanical später: <code>Probe result needs Nodal Forces</code>.</p>
  </div>

</div>

Rechnen Sie jetzt. Die zwei Lastschritte bleiben: Abgelesen wird bei Zeit 1 (4 MPa).

### Die größte Vergleichsspannung in MPa bei einem Druck von 4 MPa

<div class="numeric-question" data-answer="66.3" data-tolerance="1.3" data-points="5" data-attempts="5" data-hints="Share Topology auf None, Geometrie neu eingelesen und neu vernetzt? Alle drei Kontakte stehen auf Bonded. Abgelesen wird in Tabular Data die Zeile für Zeit 1 (4 MPa), Spalte Maximum.">
</div>

## Wer trägt die Kraft: Fuge oder Schraube?

Der Innendruck drückt die Halbschalen auseinander. Wie groß ist diese Kraft je Schraube?

Schneiden Sie die obere Halbschale frei:

<figure style="text-align:center;">
<svg viewBox="0 0 520 260" width="520" style="max-width:100%;height:auto" role="img" aria-label="Obere Halbschale freigeschnitten: Der Innendruck wirkt auf die Innenfläche, quer zur Fuge zählt die projizierte Fläche Innendurchmesser mal Länge, vier Schrauben halten dagegen">
<defs><marker id="p5hr-c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#009EE3"/></marker>
<marker id="p5hr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif" font-size="16" fill="#2E3639">
<path d="M160,170 A100,100 0 0 1 360,170 L350,170 A90,90 0 0 0 170,170 Z" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="100" y="156" width="62" height="14" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="358" y="156" width="62" height="14" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<line x1="294.4" y1="153.9" x2="334.3" y2="135.3" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5hr-c)"/>
<line x1="281.8" y1="138.9" x2="307.0" y2="102.8" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5hr-c)"/>
<line x1="260.0" y1="132.0" x2="260.0" y2="88.0" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5hr-c)"/>
<line x1="238.2" y1="138.9" x2="213.0" y2="102.8" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5hr-c)"/>
<line x1="225.6" y1="153.9" x2="185.7" y2="135.3" stroke="#009EE3" stroke-width="2.5" marker-end="url(#p5hr-c)"/>
<text x="260" y="150" text-anchor="middle" fill="#009EE3" font-weight="600">Druck p</text>
<line x1="170" y1="192" x2="350" y2="192" stroke="#2E3639" stroke-width="1.5" stroke-dasharray="6 5"/>
<line x1="170" y1="184" x2="170" y2="200" stroke="#2E3639" stroke-width="1.5"/><line x1="350" y1="184" x2="350" y2="200" stroke="#2E3639" stroke-width="1.5"/>
<text x="260" y="212" text-anchor="middle">projizierte Fläche: d<tspan baseline-shift="sub" font-size="12">i</tspan> · L</text>
<line x1="130" y1="172" x2="130" y2="226" stroke="#E53009" stroke-width="3" marker-end="url(#p5hr-r)"/>
<line x1="390" y1="172" x2="390" y2="226" stroke="#E53009" stroke-width="3" marker-end="url(#p5hr-r)"/>
<text x="130" y="248" text-anchor="middle" fill="#E53009">2 Schrauben</text>
<text x="390" y="248" text-anchor="middle" fill="#E53009">2 Schrauben</text>
<text x="16" y="60" font-style="italic" fill="#7A858B">obere Halbschale,</text>
<text x="16" y="80" font-style="italic" fill="#7A858B">freigeschnitten</text>
</g>
</svg>
</figure>

1. Der Druck wirkt auf die ganze Innenfläche. Quer zur Fuge zählt davon nur die projizierte Fläche $d_i \cdot L$, die Anteile zur Seite heben sich auf. Die Kraft auf die Halbschale ist $p \cdot d_i \cdot L$.
2. Diese Kraft halten die vier Schrauben gemeinsam, also geteilt durch 4:

$$
F_A = \frac{p \cdot d_i \cdot L}{4}
$$

Der Druck auf die untere Halbschale kommt nicht dazu: Er ist die Gegenkraft und zieht am anderen Ende derselben Schrauben.

- $F_A$: Betriebskraft je Schraube in N
- $p$: Innendruck, 4 MPa
- $d_i$: Innendurchmesser, 92 mm
- $L$: Länge des Rohrs, 200 mm
- 4: Zahl der Schrauben

### Die Betriebskraft je Schraube aus der Handrechnung in N

<div class="numeric-question" data-answer="18400" data-tolerance="200" data-points="5" data-attempts="5" data-hints="Einheiten: MPa mal mm² ergibt N.">
</div>

Jetzt messen Sie, wo diese Kraft in der FE-Rechnung ankommt:

<div class="steps" markdown="1" data-kategorie="Auswertung" data-titel="Kraft an einem Kontakt messen">

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kraft an der Trennfuge</p>
    <p><code>Rechtsklick Strukturbaum Solution → Insert → Probe → Force Reaction</code>, <code>Detailfenster → Location Method: Contact Region</code>, den Kontakt der Trennfuge wählen (<code>Bonded - SYS\Schale_oben To SYS\Schale_unten</code>).</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Kraft an der Schraube</p>
    <p>Eine zweite <code>Force Reaction</code> anlegen, diesmal mit dem Kontakt zwischen Kopf und oberem Flansch (<code>Bonded - SYS\Schale_oben To SYS\Schraube</code>).</p>
  </div>

  <div class="step">
    <p class="step-title" role="heading" aria-level="2">Auswerten und ablesen</p>
    <p><code>Rechtsklick Strukturbaum Solution → Evaluate All Results</code>, neu rechnen ist nicht nötig. Abgelesen wird der Anteil quer zur Fuge (y) bei Zeit 1.</p>
  </div>

</div>

### Die Kraft an der Trennfuge quer zur Fuge (y) in N bei einem Druck von 4 MPa, als Betrag

<div class="numeric-question" data-answer="18381" data-tolerance="200" data-points="5" data-attempts="5" data-hints="Force Reaction mit Location Method Contact Region, Kontakt Flansch an Flansch. Abgelesen wird in Tabular Data die Zeile für Zeit 1, Spalte Y, ohne Vorzeichen.">
</div>

<div class="solution-images" markdown="1">

**Einordnen: Alles verklebt**

<!-- kraftfluss-linear:start -->
<div class="sg p5kl">
<style>
.sg{margin:1em auto;text-align:center}
.sg input{position:absolute;opacity:0;pointer-events:none}
.sg-schalter{display:flex;gap:1.2em;justify-content:center;flex-wrap:wrap;align-items:center;margin:3.2em 0 .4em}
.sg-schalter label{position:relative;display:inline-flex;align-items:center;gap:.5em;cursor:pointer;padding:.35em .8em;border:1px solid #E2E8EC;border-radius:6px;background:#F2F6F9;color:#022541;font-weight:600;user-select:none}
.sg-gruppe{display:inline-flex;align-items:center;gap:.35em}
.sg-gtitel{color:#022541;font-weight:600;margin-right:.2em}
.sg-knopf{position:relative;width:38px;height:20px;border-radius:10px;background:#BEC3C6;transition:background .2s}
.sg-knopf::after{content:"";position:absolute;top:2px;left:2px;width:16px;height:16px;border-radius:50%;background:#fff;transition:left .2s}
.sg-los{position:absolute;bottom:calc(100% + 6px);white-space:nowrap;color:#7A858B;font-weight:400;font-style:italic;visibility:hidden}
.sg-los.l{right:40%}
.sg-los.r{left:40%}
.sg-los svg{vertical-align:bottom}
@keyframes sg-puls{0%{box-shadow:0 0 0 0 rgba(0,158,227,.55)}70%{box-shadow:0 0 0 10px rgba(0,158,227,0)}100%{box-shadow:0 0 0 0 rgba(0,158,227,0)}}
.sg svg.sg-bild{max-width:100%;height:auto}
.sg-text{margin:.2em 0 0;min-height:3em}
.sg-text>span{display:none}
.p5kl{max-width:860px}
#p5kl-es:checked~.sg-schalter label[for=p5kl-es]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5kl-vk:checked~.sg-schalter label[for=p5kl-vk]{background:#009EE3;color:#fff;border-color:#009EE3}
#p5kl-vk:focus-visible~.sg-schalter label[for=p5kl-vk]{outline:2px solid #009EE3}
#p5kl-vk:checked~.sg-schalter .p5kl-h0{visibility:visible}
#p5kl-vk:checked~.sg-schalter label[for=p5kl-es]{animation:sg-puls 1.6s infinite;border-color:#009EE3}
.p5kl .p5kl-es{display:none}
#p5kl-es:checked~svg .p5kl-es,#p5kl-es:checked~.sg-text .p5kl-es{display:inline}
.p5kl .p5kl-vk{display:none}
#p5kl-vk:checked~svg .p5kl-vk,#p5kl-vk:checked~.sg-text .p5kl-vk{display:inline}
#p5kl-es:checked~svg{--ff:0}
#p5kl-vk:checked~svg{--ff:0.9191}
</style>
<input type="radio" name="p5kl-es" id="p5kl-es">
<input type="radio" name="p5kl-es" id="p5kl-vk" checked>
<div class="sg-schalter">
<span class="sg-gruppe"><span class="sg-gtitel">Verbindung</span><label for="p5kl-es"><span class="sg-los l p5kl-h0">Zum Vergleich: ein Stück<svg viewBox="0 0 34 30" width="34" height="30"><path d="M3,8 Q24,6 23,22" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round"/><path d="M18,19 L23,27 L28,19 z" fill="#7A858B"/></svg></span>Share Topology (ein Stück)</label><label for="p5kl-vk">Bonded (Verbund)</label></span>
</div>
<svg class="sg-bild" viewBox="0 0 860 380" width="860" role="img" aria-label="Schnitt durch Rohrwand und Flansch mit Schraube, daneben ein Balken für die Kraft an Fuge und Schraube. Alles verklebt: Die Fuge trägt 18 381 N, an der Schraube kommen 19 N an, zusammen 18 400 N wie in der Handrechnung. Ein Stück: ein Körper ohne Fuge, die Kraft lässt sich nicht messen.">
<defs><marker id="p5kl-pn" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7A858B"/></marker><marker id="p5kl-pr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E53009"/></marker></defs>
<g font-family="Source Sans Pro, sans-serif">
<g style="transform-origin:450px 190px;transform:rotate(calc(var(--kw,0) * 1deg));transition:transform .6s">
<polygon points="176,60 204,60 204,150 450,150 450,190 176,190" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="298" y="132" width="56" height="18" rx="2" fill="#004699"/>
<line x1="190" y1="54" x2="190" y2="18" stroke="#E53009" stroke-width="3" marker-end="url(#p5kl-pr)"/>
<text x="216" y="40" fill="#E53009" font-size="17" font-weight="600">Betriebskraft 18 400 N</text>
</g>
<g style="transform-origin:450px 190px;transform:rotate(calc(var(--kw,0) * -1deg));transition:transform .6s">
<polygon points="176,320 204,320 204,230 450,230 450,190 176,190" fill="#DDE1E3" stroke="#2E3639" stroke-width="1.5"/>
<rect x="298" y="230" width="56" height="18" rx="2" fill="#004699"/>
<line x1="190" y1="326" x2="190" y2="362" stroke="#E53009" stroke-width="3" marker-end="url(#p5kl-pr)"/>
</g>
<polygon class="p5kl-es" points="176,60 204,60 204,150 450,150 450,230 204,230 204,320 176,320" fill="#E3F3FB" stroke="#2E3639" stroke-width="1.5"/>
<rect x="318" y="142" width="16" height="96" fill="#004699"/>
<g class="p5kl-es" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="170" text-anchor="start">Kraftfluss wie verklebt,</text><text x="472" y="189" text-anchor="start">nur ohne Fläche zum Messen</text><path d="M468,176 Q440,180 376,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kl-pn)"/></g>
<line class="p5kl-vk" x1="178" y1="190" x2="316" y2="190" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<line class="p5kl-vk" x1="336" y1="190" x2="448" y2="190" stroke="#00964E" stroke-width="5" stroke-linecap="round"/>
<g class="p5kl-vk" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="150" text-anchor="start">Fuge verklebt:</text><text x="472" y="169" text-anchor="start">Sie trägt 18 381 N</text><path d="M486,176 Q472,186 454,190" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kl-pn)"/></g>
<g class="p5kl-vk" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="92" text-anchor="start">Am Kopf kommen</text><text x="472" y="111" text-anchor="start">19 N an</text><path d="M468,100 Q420,106 358,140" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kl-pn)"/></g>
<g class="p5kl-vk" fill="#7A858B" font-size="16" font-style="italic"><text x="472" y="244" text-anchor="start">An der Mutter</text><text x="472" y="263" text-anchor="start">dieselben 19 N,</text><text x="472" y="282" text-anchor="start">am anderen Ende</text><path d="M468,256 Q420,262 358,240" fill="none" stroke="#7A858B" stroke-width="1.8" stroke-linecap="round" marker-end="url(#p5kl-pn)"/></g>
<line x1="620" y1="320" x2="760" y2="320" stroke="#2E3639" stroke-width="1.5"/>
<rect x="650" y="70" width="80" height="250" fill="#00964E" style="transform-box:fill-box;transform-origin:50% 100%;transform:scaleY(var(--ff,0));transition:transform .6s"/>
<line x1="620" y1="90.0" x2="760" y2="90.0" stroke="#E53009" stroke-width="1.5" stroke-dasharray="6 5"/>
<text x="766" y="88.0" font-size="15" fill="#E53009">Handrechnung</text><text x="766" y="106.0" font-size="15" fill="#E53009">18 400 N</text>
<text x="690" y="340" text-anchor="middle" font-size="16" font-weight="600" fill="#022541">Kraft an Fuge</text>
<text x="690" y="358" text-anchor="middle" font-size="16" font-weight="600" fill="#022541">und Schraube</text>
<g class="p5kl-vk" text-anchor="middle" font-size="17" font-weight="700"><text x="690" y="201.1" fill="#fff">Fuge</text><text x="690" y="223.1" fill="#fff">18 381 N</text><text x="690" y="78.0" fill="#004699">+ Schraube 19 N</text></g>
<text class="p5kl-es" x="690" y="308" text-anchor="middle" font-size="16" font-style="italic" fill="#7A858B">nicht messbar</text>
</g>
</svg>
<p class="sg-text">
<span class="p5kl-vk"><strong>Alles verklebt:</strong> Fuge 18 381 N + Schraube 19 N = 18 400 N. Die FE-Rechnung bestätigt die Handrechnung. Größte Spannung: 66,3 MPa.</span>
<span class="p5kl-es"><strong>Ein Stück:</strong> Die Spannung ist fast dieselbe (66,2 MPa), die Kraft verteilt sich also praktisch gleich. Ablesen lässt sie sich nur nicht: Ohne Kontakt fehlt die Fläche für die <code>Force Reaction</code>.</span>
</p>
</div>
<!-- kraftfluss-linear:ende -->

| Rechnung | Trennfuge | Rechnung | Spalt innen | Spannung Rohrinnenwand | Schraubenkraft |
|---|---|---|---|---|---|
| Ein Stück | ein Körper | linear | 0 | 66,2 MPa | nicht ablesbar (kein Kontakt) |
| **Alles verklebt** | **`Bonded` (Verbund)** | **linear** | **0** | **66,3 MPa** | **19 N** |

- Der Test „Last verdoppeln“: Bei Zeit 2 (8 MPa) stehen 132,6 MPa, wieder das Doppelte. Verklebt bleibt die Rechnung linear.
- Mit Kontakten lässt sich jede Fuge einzeln ändern. Das nutzen Sie jetzt.

</div>

Weiter: [Nichtlinearer Kontakt](Kontakt_nichtlinear.md).
